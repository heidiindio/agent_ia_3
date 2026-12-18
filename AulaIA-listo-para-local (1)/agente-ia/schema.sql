create extension if not exists vector;

create table if not exists knowledge_chunks (
  id bigserial primary key,
  source text not null,
  chunk_index integer not null,
  content text not null,
  embedding vector(1536) not null,
  unique (source, chunk_index)
);
create index if not exists knowledge_chunks_embedding_idx
  on knowledge_chunks using hnsw (embedding vector_cosine_ops);

create table if not exists conversations (
  id uuid primary key,
  user_id uuid not null references auth.users(id) on delete cascade,
  title text not null,
  created_at timestamptz not null default now()
);
create index if not exists conversations_owner_idx on conversations(user_id, created_at desc);

create table if not exists chat_messages (
  id bigserial primary key,
  conversation_id uuid not null references conversations(id) on delete cascade,
  role text not null check (role in ('user','assistant')),
  content text not null,
  sources text[] not null default '{}',
  created_at timestamptz not null default now()
);
create index if not exists chat_messages_conversation_idx on chat_messages(conversation_id, id);

alter table conversations enable row level security;
alter table chat_messages enable row level security;
alter table knowledge_chunks enable row level security;
create policy "owners can read conversations" on conversations for select to authenticated using (user_id = auth.uid());
create policy "owners can create conversations" on conversations for insert to authenticated with check (user_id = auth.uid());
create policy "owners can read messages" on chat_messages for select to authenticated
  using (exists (select 1 from conversations c where c.id = conversation_id and c.user_id = auth.uid()));
-- La API del servidor usa la conexión Postgres; valida el JWT y la propiedad de cada conversación.
