-- Enable UUID extension
create extension if not exists "uuid-ossp";

-- Table: processes
create table if not exists processes (
    id uuid primary key default gen_random_uuid(),
    admin_token uuid default gen_random_uuid(),
    description text not null,
    diagram_data jsonb,
    created_at timestamptz default now(),
    updated_at timestamptz default now()
);

-- Table: suggestions
create table if not exists suggestions (
    id uuid primary key default gen_random_uuid(),
    process_id uuid references processes(id) on delete cascade,
    suggested_text text not null,
    status text check (status in ('pending', 'accepted', 'rejected')) default 'pending',
    created_at timestamptz default now()
);

-- Indexes for performance
create index if not exists idx_suggestions_process_id on suggestions(process_id);
create index if not exists idx_processes_admin_token on processes(admin_token);

-- Trigger for updated_at
create or replace function update_updated_at_column()
returns trigger as $$
begin
    new.updated_at = now();
    return new;
end;
$$ language plpgsql;

create trigger update_processes_updated_at
before update on processes
for each row
execute function update_updated_at_column();
