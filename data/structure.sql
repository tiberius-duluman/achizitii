create table CPV
(
    id integer primary key  autoincrement,
    cod varchar(32) not null,
    nume varchar(128) not null,

    unique ( cod ),
    unique ( nume )
);

create table Stari
(
    id integer primary key  autoincrement,
    nume varchar(128) not null,

    unique ( nume )
);

create table Clienti
(
    id integer primary key  autoincrement,
    cod_fiscal varchar(32) not null,
    nume varchar(128) not null,

    unique ( cod_fiscal ),
    unique ( nume )
);

create table Achizitii
(
    id integer primary key autoincrement,
    cod varchar(32) not null,
    nume varchar(128) not null,
    autoritate integer not null,
    ofertant integer not null,
    valoare_estimata numeric(32, 2) not null,
    valoare_achizitie numeric(32, 2) not null,
    cpv integer not null,
    data_publicare datetime not null,
    stare integer not null,
    data_finalizare datetime not null,

    unique ( cod ),
    foreign key ( autoritate ) references Clienti ( id ),
    foreign key ( ofertant ) references Clienti ( id ),
    foreign key ( cpv) references CPV ( id ),
    foreign key ( stare ) references Stari ( id )
)
