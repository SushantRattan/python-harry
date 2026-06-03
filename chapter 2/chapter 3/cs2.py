letter = ''' Dear <|name|>,
            You are invited to the party on
             <|date|>.'''
print(letter.replace('<|name|>', 'John').replace('<|date|>', '20th June 2024'))