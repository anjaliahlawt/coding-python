
# even number

# num=[1,2,6,7,24,26]
# n=len(num)
# for e in num:
#     if e%2==0:
#         print(f"even number is {e}")
#     else:
#         print(f"odd number is {e}")

num=[1,2,3,4,8,10,66]
def even(num): 
 result=[];
 n=len(num)
 for s in num:
  if(s%2==0):
   result.append(s);
 return result;
print(even(num))




