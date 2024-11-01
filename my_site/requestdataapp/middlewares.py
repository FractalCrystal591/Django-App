import time
from django.http import HttpRequest
from django.shortcuts import render


def set_useragent_as_request_middleware(get_response):

    print("Initial call")

    def middleware(request: HttpRequest):

        print("before get responce")

        request.user_agent = request.META["HTTP_USER_AGENT"]
        response = get_response(request)

        print("after get responce")

        return response

    return middleware


class CountRequestsMiddleware:
    def __init__(self, get_responses):
        self.get_responses = get_responses
        self.requests_count = 0
        self.responses_count = 0
        self.exceptions_count = 0
        self.user_ip_and_time = {}

    def __call__(self, request: HttpRequest):
        # time_delay = 10
        #
        # if not self.user_ip_and_time:
        #     print("First time")
        #
        # else:
        #     if (round(time.time()) + 1) - self.user_ip_and_time['time'] < time_delay \
        #     and self.user_ip_and_time['ip_address'] == request.META.get("REMOTE_ADDR"):
        #
        #         print("It took less than 10 seconds to request from your IP address")
        #         return render(request, 'requestdataapp/enter_error.html')
        #
        # self.user_ip_and_time = {"time": round(time.time()), "ip_address": request.META.get("REMOTE_ADDR")}

        self.requests_count += 1
        print("requests count", self.requests_count)
        response = self.get_responses(request)
        self.responses_count += 1
        print("responses count", self.responses_count)

        return response

    def process_exception(self, request: HttpRequest, exception: Exception):
        self.exceptions_count += 1
        print("get", self.exceptions_count, "exception so far")
