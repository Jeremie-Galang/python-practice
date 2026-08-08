#make a list of numbers
nums = [2, 7, 11, 15]
#set our target number
target = 9

#create our loop the check the items in our nums list
#i helps us find the pair for target_number
#c is the loop variable
for i, c in enumerate(nums):
    #target is subtracted to c 
    #after geting the difference python will check the list for the nearest number to add to get our target
    target_number = (target - c)
    #checks if target number is in array
    if target_number in nums and i < nums.index(target_number):
        #makes sure we won't print same output twice
        #i is smaller because the smaller number gets printed first
        # nums.index(target_number) is bigger so that it print the bigger number next to i
        print(i, nums.index(target_number))
        #print out our result
    