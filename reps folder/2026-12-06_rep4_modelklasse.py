class Base(declerativebase):
    return pass

class Meal(Base):
    __tablename__ = "meals"

    id: 
    name:
    calories:

    #missed Mapped[] met de waarde waar na ik mapped_column() met type moet invullen

    #toevoegen kolom
    # id: Mapped[int] = mapped_column(primary_key=True)

    #return pass bestaat niet bij class base het had alleen pass moeten zijn 

    class Base(DeclarativeBase):
        pass

    class Meal(Base):
        __tablename__ = "meals"
        id: Mapped[int] = mapped_column(primary_key=True)
        name: Mapped[str] = mapped_column(String(100))
        calories: Mapped[int] = mapped_column(Integer)