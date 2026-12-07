class Meal(Base):
    #tablenaam maken
    __tablename__ = "meals"

    #kolommen maken 
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(varchar(100))
    calories: Mapped[int] = mapped_column(Integer)

    #varchar is SQL naam moet String zijn in SQLalchemy