#calorie route
#route url get
@app.route('/api/stats/calories')
def api_view_calories():
    #datum url lezen
    day = request.args.get("date")
    #controleren met validator check_date
    error = check_date(day)
    if error is None:
        return jsonify(error), 404
    
    #tekst omzetten naar datum
    day_date = strftime()
    #sessie openen en som ophalen voor die datum
    with sessionlocal() as session:

    #json terug geven met date en calories


    #regel 9 moet is not none zijn ipv none omdat none betekent dat er geen fout is en de error code moet 400 zijn

    #regel 13 mpet strptime zijn niet strftime -> juiste syntax is datetime.strptime(day, %d-%m-%y)
    #strptime = tekst naar datum en strftime = datum naar tekst
    #de rest niet kunnen afmaken


    #openen van verbinding met database. with sluit hem automatisch weer als het blok klaar is
    with SessionLocal() as session: 
        
        #dit stelt een vraag op maar stuurt hem nog niet weg zoals een briefje met een vraag
        # Meal.calories: de kolom met calorieen
        # func.sum: telt die bij elkaar op
        # func.coalesce(...,0): als er niets te tellen is geef 0 en niet None
        # .where(Meal.date == day_date): alleen de maaltijden van die dag
        stmt = select(func.coalesce(func.sum(Meal.calories), 0)).where(Meal.date == day_date)

        #hier geef je het briefje aan de database en je krijgt het ene antwoord terug (scalar betekent 1 enkele waarde)
        total = session.scalar(stmt)

        #stuurt het antwoord terug als een json
        return jsonify({"date": day, "calories": total})

    # 4 stappen:
    # - open de verbinding
    # - schrijf de vraag op
    # - stuur hem weg 
    # - geef het antwoord terug 