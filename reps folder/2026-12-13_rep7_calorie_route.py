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