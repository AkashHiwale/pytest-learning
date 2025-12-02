def get_weather(temperature):
    if temperature > 30:
        return "It's a hot day"
    elif 20 <= temperature <= 30:
        return "It's a warm day"
    elif 10 <= temperature < 20:
        return "It's a cool day"
    else:
        return "It's a cold day"