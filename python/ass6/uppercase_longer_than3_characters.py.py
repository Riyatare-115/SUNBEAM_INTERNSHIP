#Q19.From a list of strings, use filter()
 #to select strings longer than 3 characters, then use map()to convertthem to uppercase.
def fun9():
    names=['riya','Pranali','Rahul','sima','Ram','Sham','Om']
    len1 = lambda l :len(l)>3
    len_list=list(filter(len1,names))
    print(f"Length of strings greater than 3= {len_list}")

    upper=lambda l : l.upper()
    upper_list=list(map(upper,len_list))
    print(f"Upper List = {upper_list}")
fun9()