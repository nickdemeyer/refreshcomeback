
#klasse met tablenaam
#kolommen met types
#koppeling naar user_id en to_dict

class Meal(Base):
    tablename = "meals"


#tablename moest met underscores groot veel tijd verloren met kijken naar import maar hier is sqlalchemyn iet geinstalleerd