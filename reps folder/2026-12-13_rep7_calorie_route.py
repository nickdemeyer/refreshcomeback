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
    day = strftime()
    #sessie openen en som ophalen voor die datum
    #json terug geven met date en calories


    #regel 9 moet is not none zijn ipv none omdat none betekent dat er geen fout is en de error code moet 400 zijn

    #regel 13 mpet strptime zijn niet strftime -> juiste syntax is datetime.strptime(day, %d-%m-%y)
    #strptime = tekst naar datum en strftime = datum naar tekst
    #de rest niet kunnen afmaken