create database users;
use users;
create table kadai2_users(
    id varchar(255) not null,
    name varchar(255) not null,
    age varchar(255) not null,
    gender varchar(255) not null,
    primary key (id)
);

insert into kadai2_users (id, name, age, gender)values
    (1121, 'tamura', 14, '男'),
    (1122, 'yamada', 25, '男'),
    (1123, 'suzuki', 30, '女'),
    (1124, 'tanaka', 19, '女'),
    (1125, 'kobayashi', 22, '男'),
    (1126, 'nakamura', 27, '女'),
    (1127, 'kato', 18, '男'),
    (1128, 'inoue', 35, '女'),
    (1129, 'matsuda', 40, '男'),
    (1130, 'saito', 16, '女');

