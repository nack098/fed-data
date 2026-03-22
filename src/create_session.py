from utils import Result
from requests import Session


class CreateSession:
    headers: dict
    cookies: dict

    def __init__(self, headers: dict = None, cookies: dict = None):
        self.headers = headers if headers else {}
        self.cookies = cookies if cookies else {}

    def __call__(self, result: Result) -> Result:
        session = Session()

        session.headers.update(self.headers)
        session.cookies.update(self.cookies)

        return Result({
            "session": session,
            "value": result.value
        })
