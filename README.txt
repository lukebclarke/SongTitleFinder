To start the microservices:
- Start the catalogue microservice (python3 catalogue.py)
- In separate terminal, set the AUDd key (env name is AUDD_KEY)
    - Run the convert microservice (python3 convert.py)

To run the tests:
    - python -m unittest test-catalogue.py
    - python -m unittest test-convert.py