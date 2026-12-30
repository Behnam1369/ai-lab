import requests
from minsearch import Index

def employees(): 
    return [
      {
          'name': 'Carlos Tevez',
          'field': 'accounting',
          'skills': 'cost reporting audit receipt payment',
          'joined_at': '2017-03-01'
      },
      {
          'name': 'Andre Onana',
          'field': 'IT',
          'skills': 'network linux windows',
          'joined_at': '2018-12-01'
      },
      {
          'name': 'Edinson Cavani',
          'field': 'IT',
          'skills': 'html css javascript',
          'joined_at': '2018-03-01'
      },
      {
          'name': 'Eric Djembajemba',
          'field': 'commerce',
          'skills': 'polymer sale',
          'joined_at': '2016-12-01'
      },
      {
          'name': 'Denis Bergkamp',
          'field': 'commerce',
          'skills': 'chemical logistic',
          'joined_at': '2018-01-01'
      },
      {
          'name': 'Dani Alvez',
          'field': 'IT',
          'skills': 'network helpdesk',
          'joined_at': '2022-01-01'
      },
      {
          'name': 'Karim Benzema',
          'field': 'IT',
          'skills': 'network helpdesk',
          'joined_at': '2024-01-01'
      }
    ]

def build_index(employees):
    index = Index(
        text_fields=["name", "field", "skills"],
        keyword_fields=[]
    )

    index.fit(employees)
    return index


