from app import app, db, User, Club, Event, Feedback, UserClub

with app.app_context():
    print("Cleaning up test data...")
    
    # Delete Test Clubs
    clubs = Club.query.filter(Club.name.like('%Test Club%')).all()
    for c in clubs:
        print(f"Deleting Club: {c.name}")
        
        # 1. Delete Members
        members = UserClub.query.filter_by(club_id=c.id).all()
        for m in members:
            db.session.delete(m)
            
        # 2. Delete Feedback
        feedbacks = Feedback.query.filter_by(club_id=c.id).all()
        for f in feedbacks:
            db.session.delete(f)
            
        # 3. Delete Events
        events = Event.query.filter_by(club_id=c.id).all()
        for e in events:
            db.session.delete(e)
            
        # 4. Delete the Club itself
        db.session.delete(c)
        
    # Delete Test Users (after clubs/memberships are gone)
    users = User.query.filter(User.username.like('%testuser%') | User.username.like('%TestUser%') | User.username.like('%Thorve%')).all()
    for u in users:
        db.session.delete(u)
        print(f"Deleted User: {u.username}")

    db.session.commit()
    print("Cleanup complete.")
