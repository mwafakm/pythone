




myFavoreteWebs = []

maximumWebs = 5


while maximumWebs > 0 :
    web = input("Website name without https:// ")

    #add the nwe website to the list 
    myFavoreteWebs.append(f"https://{web.strip() . lower() }")

    maximumWebs -=1 

    print(f"Website added, {maximumWebs} places Left")
    print(myFavoreteWebs)

else:
    print("Bookmark IS Full, You can not add more websites")

if len(myFavoreteWebs) > 0:
    print("Your Favorite Websites are:")
    for w in myFavoreteWebs:
        print(w)

        index += 1
        




