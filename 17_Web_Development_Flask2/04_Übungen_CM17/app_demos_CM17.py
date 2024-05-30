# DEMO-APP für C2C CM17

from flask import Flask, render_template, abort, url_for

app = Flask(__name__)

##########################
## DEMO Jinja Inheritance
##########################
# siehe auch demo_template_base.html, demo_template_child.html


@app.route("/demos/inheritance/<name>")
def demos_inheritance(name: ["child0", "child1", "child2", "child3"]):
    """demo jinja inheritance
    Annotations are use as examples in endpoint /
    """
    if name in ["child0", "child1", "child2", "child3"]:
        return render_template(f"demo_template_{name}.html")
    else:
        abort(404)


##########################
# DEMO flask.request
##########################

from flask import request, escape


# Hilfsfunktion
def req_dict(request):
    """Gibt ausgewählte Attribute eines Objektes flask_request als Dictionary zurück"""
    attributes = [
        "method",
        "headers",
        "data",
        "args",
        "base_url",
        "charset",
        "content_encoding",
        "content_length",
        "content_type",
        "date",
        "endpoint",
        "form",
        "full_path",
        "host",
        "host_url",
        "path",
        "query_string",
        "remote_addr",
        "remote_user",
        "scheme",
        "url",
        "url_charset",
        "url_root",
        "url_rule",
        "user_agent",
        "values",
        "view_args",
    ]
    return {a: str(request.__getattr__(a)) for a in attributes}


# Endpunkt zeigt Inhalt des Requests
# Beispiel:
# /demos/request/any
# /demos/request/any?a=0&b=stockholm

# Beispiele für Attribute des Objektes request
attributes = ["method", "headers", "data", "args", "base_url", "host_url", "user_agent"]


@app.route("/demo/request/<path:purl>")
def show_request(purl):
    # Das Objekt besitzt verschiedene Attribute. Hier beispielhaft args
    print("args", request.args)
    # Abfrage einer Liste von Attributen mittels __getattr__
    for attribute in attributes:
        print(attribute, request.__getattr__(attribute))
    return "<br><hr>".join(
        [f"Attribute: {a}<br>Wert:{request.__getattr__(a)}" for a in attributes]
    )


##########################
# DEMO Funktion flask.make_response
##########################

from flask import make_response, request, json, url_for


@app.route("/demos/response/<var>")
def demos_response(var: ["html", "msg", "other"]):
    """demo function flask.make_response"""
    response_str = (
        "Siehe zusätzlichen Response-Header mittels Development-Modus des Browsers."
    )
    if var == "html":
        response = make_response(response_str, 200)  # Erstellt ein Response-Objekt
        response.headers["my_header"] = "This is html."  # weiterer Header
    elif var == "json":
        jd = json.dumps({"msg": response_str})
        response = make_response(jd, 200)  # Erstellt ein Response-Objekt
        response.headers["my_header"] = "This is json."  # weiterer Header
    else:
        response = make_response("", 301)  # Weist Umleitung/Redirect an
        response.headers["Location"] = url_for(
            "demos_response", var="html"
        )  # URL der Umleitung
    print(response.status_code)
    print(response.headers)
    return response


@app.route("/")
def content():
    """Root - Zeigt Beschreibung der Demo-App"""
    rules = []
    for rule in app.url_map.iter_rules():
        var_values_dict = app.view_functions[rule.endpoint].__annotations__
        examples_urls = []
        for var in var_values_dict:
            for value in var_values_dict[var]:
                url = url_for(
                    app.view_functions[rule.endpoint].__name__, **{var: value}
                )
                examples_urls.append(url)
        rules.append(
            dict(
                rule=rule.rule,
                methods=rule.methods,
                view=app.view_functions[rule.endpoint].__name__,
                doc=app.view_functions[rule.endpoint].__doc__,
                urls=examples_urls,
            )
        )
        print(rules)
    return render_template("demo_content.html", rules=rules)


@app.route("/demos/example/<var>")  # Request zuordnen
def response(var: ["example"]):  # Variable verfügbar
    """example flask.request and flask.make_response"""
    # Requestdaten auswerten                             # u.a.
    print(request.get_data())  # Daten aus Body (raw)
    print(request.method)  # Methode
    print(request.headers)  # Header (dict)
    print(request.args)  # Queryparameter der url
    #############################
    # Do something with Python! #                        # Was auch immer!
    #############################
    # Response erstellen
    response = make_response("Content", 200)  # Content ud Status-Code
    print(response.status_code)  # Status-Code
    print(response.headers)  # Response-Headers
    response.headers["my header"] = "my header info"  # weitere Header
    return response


if __name__ == "__main__":
    app.template_folder = "templates"
    print("URL MAP:")
    print(app.url_map)
    app.run(host="127.0.0.1", port="5002", debug=True)
