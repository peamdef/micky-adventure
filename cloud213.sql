-- Run in a dedicated Supabase project, not an unrelated existing database.
begin;
create table if not exists public.mickey_saves (
 user_id uuid primary key references auth.users(id) on delete cascade,
 revision bigint not null check (revision > 0),
 updated_at timestamptz not null default now(),
 payload jsonb not null check (octet_length(payload::text) <= 100000)
);
alter table public.mickey_saves enable row level security;
revoke all on public.mickey_saves from public, anon, authenticated;
grant select on public.mickey_saves to authenticated;
drop policy if exists mickey_own_read on public.mickey_saves;
create policy mickey_own_read on public.mickey_saves for select to authenticated using ((select auth.uid()) = user_id);
create or replace function public.mickey_put_save(p_expected bigint, p_payload jsonb)
returns bigint language plpgsql security definer set search_path = '' as $$
declare owner_id uuid := auth.uid(); result_revision bigint;
begin
 if owner_id is null then raise exception 'authentication_required'; end if;
 if p_expected is null or p_expected < 0 or p_payload is null
    or octet_length(p_payload::text)>100000 or jsonb_typeof(p_payload) is distinct from 'object'
    or p_payload->>'v' is distinct from '1'
    or jsonb_typeof(p_payload->'rings') is distinct from 'array'
    or jsonb_typeof(p_payload->'crystals') is distinct from 'array'
    or jsonb_typeof(p_payload->'quest') is distinct from 'number'
    or jsonb_typeof(p_payload->'x') is distinct from 'number'
    or jsonb_typeof(p_payload->'z') is distinct from 'number'
 then raise exception 'invalid_save'; end if;
 if jsonb_array_length(p_payload->'rings')<>24 or jsonb_array_length(p_payload->'crystals')<>3
    or (p_payload->>'quest')::numeric not in (0,1,2,3)
    or abs((p_payload->>'x')::numeric)>=10000 or abs((p_payload->>'z')::numeric)>=10000
 then raise exception 'invalid_save'; end if;
 if p_expected=0 then
  insert into public.mickey_saves(user_id,revision,payload) values(owner_id,1,p_payload)
  on conflict (user_id) do nothing returning revision into result_revision;
 else
  update public.mickey_saves set revision=revision+1,payload=p_payload,updated_at=now()
  where user_id=owner_id and revision=p_expected returning revision into result_revision;
 end if;
 if result_revision is null then raise exception 'save_conflict'; end if;
 return result_revision;
end; $$;
revoke all on function public.mickey_put_save(bigint,jsonb) from public, anon;
grant execute on function public.mickey_put_save(bigint,jsonb) to authenticated;
commit;
