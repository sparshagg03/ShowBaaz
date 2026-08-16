import sqlite3
from db.connection import DatabaseConnection
from models.movieevent import MovieEvent
from logger.logger import app_logger

class MovieEventDB:
    def __init__(self):
        self.db=DatabaseConnection()
        self.conn=self.db.get_connection()

    def add_movie_event(self,movie_event):
        try:
            cursor = self.conn.cursor()
            params=(movie_event.user_id,movie_event.title,movie_event.event_type)
            query="insert into movie_events(user_id,title,event_type) values (?,?,?)"
            cursor.execute(query,params)
            self.conn.commit()
            app_logger.debug(f"Added {movie_event.title} Movie/Event")
            return cursor.lastrowid
        except sqlite3.Error as e:
            app_logger.error(f"Error while adding movie event: {e}")
            raise

    def get_available_movie_events(self):
        try:
            cursor=self.conn.cursor()
            query="select distinct m.movie_event_id,m.user_id,m.title,m.event_type from movie_events m,shows s where m.movie_event_id=s.movie_event_id"
            cursor.execute(query)
            results=cursor.fetchall()
            if results:
                all_movie_events=[]
                for result in results:
                    all_movie_events.append(MovieEvent(*result))
                    app_logger.info(f"Found {len(all_movie_events)} Movie/Events")
                return all_movie_events
            else:
                app_logger.warning("No Movie/Events found")
                return []
        except sqlite3.Error as e:
            app_logger.error(f"Error while adding movie event: {e}")
            raise

    def get_movie_event_by_id(self,user_id):
        try:
            cursor = self.conn.cursor()
            query = "select m.movie_event_id,m.user_id,m.title,m.event_type from movie_events m where m.user_id=?"
            cursor.execute(query,(user_id,))
            results = cursor.fetchall()
            if results:
                all_movie_events = []
                for result in results:
                    all_movie_events.append(MovieEvent(*result))
                    app_logger.info(f"Found {len(all_movie_events)} Movie/Events for User:{user_id}")
                return all_movie_events
            else:
                app_logger.info(f"Found 0 Movie/Events for User:{user_id}")
                return []
        except sqlite3.Error as e:
            app_logger.error(f"Error while getting movie event: {e}")
            raise