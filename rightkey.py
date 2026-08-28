try:
    dict={"berry":1,"cherry":2}
except KeyError:
    print("error")
finally:
    print("final block")