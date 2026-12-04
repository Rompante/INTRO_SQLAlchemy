from sqlalchemy.orm import sessionmaker
from models import User,db


def register_user(u: User):
    Session = sessionmaker() # Variavel que permite criar uma conexão
    
    #Context manager
    with Session(bind=db) as session:
        user_found = session.query(User).filter(User.username == u.username).first()
        # SELECT * FROM users WHERE username = u.username LIMIT 1
        if user_found:
            raise ValueError("Already exists an user with this username") # Lança uma exceção caso já exista um usuário com o mesmo username
        else:
            try:
                session.add(u) # Adiciona o usuário na sessão
                session.commit() # Salva as alterações no banco de dados
                print("User created with success")
            except Exception as e:
                session.rollback() # Desfaz as alterações caso ocorra algum erro
                print(f"Error: {e}")


nu = User("admin","Administrator",True,True)
register_user(nu)