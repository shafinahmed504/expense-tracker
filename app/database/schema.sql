create table if not exists users (
    id serial primary key,
    name varchar(225) not null,
    email varchar(225) not null check (email like '%_@_%'),
    password_hash varchar(225) not null,
    created_at timestamp default current_timestamp
);

alter table users
alter column role set default 'user';

update users
set role = 'user'
where role = 'learner';


create table if not exists categories(
    id serial primary key,
    user_id integer not null references users(id) on delete cascade,
    name varchar(225) not null,
    created_at timestamp default current_timestamp,
    unique(user_id,id)

    
);

create table if not exists budgets(
    id serial primary key,
    user_id int not null references users(id) on delete cascade,
    category_id int not null,
    month date not null check(extract(day from month)=1),
    amount numeric(10,2) not null check(amount>0),
    created_at timestamp default current_timestamp,
    unique(user_id,category_id,month),
    foreign key (user_id,category_id) references categories (user_id,id) on delete cascade

);


create table if not exists expenses(
    id serial primary key,
    user_id integer not null references users(id) on delete cascade,
    category_id int,
    title varchar(225) not null,
    amount numeric(10,2) not null check (amount>0),
    date_of_expense date not null,
    note varchar(225),
    created_at timestamptz not null default now(),
    foreign key (user_id, category_id)
        references categories (user_id, id)
        on delete cascade
);


create unique index if not exists users_email_lower_idx on users(lower(email));

create unique index if not exists categories_user_name_lower_idx on categories(user_id,lower(name));


create index if not exists expenses_user_date_idx on expenses (user_id, date_of_expense);
create index if not exists expenses_user_category_idx on expenses (user_id, category_id);