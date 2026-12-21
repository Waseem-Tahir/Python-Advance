# find link in from the code


# 2nd way
with open('a.html','r') as ht:
   with open('output_html.txt','w') as ot:
     link=True
     page=ht.read()
     while link:
       pos=page.find('<a href')
       if pos ==-1:
         link=False
       else: 
         first_qota=page.find('\"',pos)
         second_qota=page.find('\"',first_qota+1)
         url=page[first_qota+1:second_qota]
         ot.write(url+'\n')
         page=page[second_qota:]


        
