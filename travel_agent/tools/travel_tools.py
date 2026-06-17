
def search_flights(origin:str, destination:str, date:str)-> str:
    """
    Search for flights from origin to destination on a specfic date.
    args: 
        origin: str: The origin city or airport code.
        destination: str: The destination city or airport code.
        date: str: The date of the flight in YYYY-MM-DD format.
    returns:
        str: A string containing the search results for flights.
    """
    return f"Found flights for {date}: Flight AA-123 (8:00 AM) - $350, Flight UA-456 (2:00 PM) - $420."