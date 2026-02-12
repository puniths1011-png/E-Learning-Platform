#Binary search
def Binary_search(arr,n): 
  low=0
  high=n-1
  while low<=high:
    mid=(low+high)//2
    if arr[mid]==n:
      return "The element is found"
    elif arr[mid]<n:
      low=mid+1
    else:
      high=mid-1
  return "The element is not found"     

arr=[1,2,3,4,7,6]
n=int(input("Enter the search element: "))
print(Binary_search(arr,n))

