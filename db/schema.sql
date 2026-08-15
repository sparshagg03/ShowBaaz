pragma foreign_keys=on;
create table if not exists users(user_id integer primary key autoincrement,
username text not null unique,password text not null);

create table if not exists movie_events(movie_event_id integer primary key autoincrement,
user_id integer not null,title text not null,
event_type text not null,
foreign key(user_id) references users(user_id));

create table if not exists venue(venue_id integer primary key autoincrement,
venue_name text not null,venue_address text not null,
user_id integer not null,
unique(user_id,venue_name, venue_address),
foreign key(user_id) references users(user_id));

create table if not exists shows(show_id integer primary key autoincrement,
movie_event_id integer not null,
venue_id integer not null,
start_time integer not null,end_time integer not null,
foreign key(movie_event_id) references movie_events(movie_event_id),
foreign key(venue_id) references venue(venue_id),
check(end_time>start_time));

create table if not exists seats(seat_id integer primary key autoincrement,
venue_id integer not null,seat_number text not null,category text not null,
foreign key(venue_id) references venue(venue_id),
unique(venue_id,seat_number));

create table if not exists show_pricing(show_id integer not null,category text not null,price integer not null check(price>0),
primary key(show_id,category),foreign key(show_id) references shows(show_id) ON DELETE CASCADE
);

create table if not exists bookings(booking_id integer primary key autoincrement,show_id integer not null,
user_id integer not null,status text not null default "CONFIRMED",total_amount integer,
foreign key(user_id) references users(user_id),
foreign key(show_id) references shows(show_id));

create table if not exists booked_seats(booking_id integer not null,
show_id integer not null,seat_id integer not null,
primary key(show_id,seat_id),
foreign key(booking_id) references bookings(booking_id),
foreign key(show_id) references shows(show_id),
foreign key(seat_id) references seats(seat_id));