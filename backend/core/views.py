from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse
import json
from django.db import connection
from django.views.decorators.csrf import csrf_exempt


def test_api(request):
    return JsonResponse({
        "status": "OK",
        "message": "API Django fonctionne"
    })


import json
from django.db import connection
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt


@csrf_exempt
def execute_sql(request):
    """
    Body attendu :
    {
        "query": "SELECT * FROM myapp_item;"
    }
    """

    if request.method != "POST":
        return JsonResponse({"error": "POST only"}, status=405)

    try:
        body = json.loads(request.body)
        query = body.get("query")

        if not query:
            return JsonResponse({"error": "No SQL query provided"}, status=400)

        with connection.cursor() as cursor:
            cursor.execute(query)

            # Si c'est un SELECT
            if query.strip().lower().startswith("select"):
                columns = [col[0] for col in cursor.description]
                rows = cursor.fetchall()

                results = [
                    dict(zip(columns, row))
                    for row in rows
                ]

                return JsonResponse({
                    "type": "select",
                    "results": results
                })

            # Sinon (INSERT / UPDATE / DELETE / etc.)
            else:
                return JsonResponse({
                    "type": "write",
                    "rows_affected": cursor.rowcount
                })

    except Exception as e:
        return JsonResponse({
            "error": str(e)
        }, status=500)


from django.http import JsonResponse
from django.db import connection


def execute_sql_browser(request):
    """
    Exemple :
    http://127.0.0.1:8000/api/sql/?q=SELECT * FROM core_item;
    """

    query = request.GET.get("q")

    if not query:
        return JsonResponse({"error": "No SQL query provided"}, status=400)

    try:
        with connection.cursor() as cursor:
            cursor.execute(query)

            # SELECT
            if query.strip().lower().startswith("select"):
                columns = [col[0] for col in cursor.description]
                rows = cursor.fetchall()

                results = [
                    dict(zip(columns, row))
                    for row in rows
                ]

                return JsonResponse(results, safe=False)

            # AUTRES
            else:
                return JsonResponse({
                    "rows_affected": cursor.rowcount
                })

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)
