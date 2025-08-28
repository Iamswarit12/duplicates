studentdate = {'id1':
               {'name': ['suway'],
                'class': ['V'],
                'subject_integration': ['english, maths, science']
                },
'id2': {'name': ['Swaritthegreat'],
                'class': ['V'],
                'subject_integration': ['english, maths, science']
                },
'id3':{'name': ['Swaritthegreat'],
                'class': ['V'],
                'subject_integration': ['english, maths, science']
                },
'id4':{'name': ['soham'],
                'class': ['V'],
                'subject_integration': ['english, maths, science']
                },
}

result = {}

for key,value in studentdate.items():
    if value not in result.values():
        result[key] = value

print(result)