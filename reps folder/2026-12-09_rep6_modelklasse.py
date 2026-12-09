class Meal(Base):
    __tablename__ = "meals"

    id: Mapped[int] = column_mapped(primary_key=True)
    name: Mapped[str] = column_mapped(String(100))
    calories: Mapped[int] = column_mapped(Integer)

    user_id: Mapped[int] = #?

    def to_dict(self):
        meal = {"id": self.id,
                "name": self.name,
                "calories": self.calories,
                "user_id": self.user_id}
        return meal

#mistake 1: column_mapped moet mapped_column zijn
#foreignkey een kolom die id van andere table bewaart
#mistake2: user_id: Mapped[int] = mapped_column(ForeignKey("users.id")) -> tabelnaam.kolomnaam

#self -> self is het object waarop je de methode aanroept zonder self weet je niet welke velden hij moet nemen