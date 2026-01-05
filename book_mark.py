#--Simple Mookmark mange--

#Empty List To Fill Later 
myFavouriteWebs = []


#maximum Allowed wevsites

maximumWebs = 5

while maximumWebs > 0 :
  #Input The New Website 
  web = input("Website Name Without https:// ")
  #Add The New Website To The List 
  myFavouriteWebs.append(f"https://{web.strip().lower()}")

  #Decrease One Number From Allowed Websites
  maximumWebs -=1

  #print The Add Message 
  print(f"Website Added, {maximumWebs} places Left")

  #print The List
  print(myFavouriteWebs)

else :
  print("Bookmark Is Full, You Cant Add More  ")



#Check If List Is Not Empty

if len(myFavouriteWebs)> 0 :
   
   #Sort The List 
   myFavouriteWebs.sort()

   index = 0 

   print("printing The List Of Websites In Your Bookmark")

   while index < len(myFavouriteWebs):
     print(myFavouriteWebs[index])

     index +=1


