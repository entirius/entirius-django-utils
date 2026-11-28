# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at https://mozilla.org/MPL/2.0/.

import json

from django.http import JsonResponse
from django.test import RequestFactory

from django_utils.api.decorators import api_view


@api_view
def _unsupported_view(request) -> dict:
    return {"not": "a response"}


def test_unsupported_return_type_gets_the_error_json_response():
    response = _unsupported_view(RequestFactory().get("/"))

    assert isinstance(response, JsonResponse)
    assert response.status_code == 500
    assert json.loads(response.content) == {"error": "view returned unsupported response type"}
