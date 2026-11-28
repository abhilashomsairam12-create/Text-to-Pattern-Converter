
word = input("Enter a sentence: ").upper()
n = int(input("Enter pattern size: "))

half = n // 2 + 1

for ch in word:
    if ch == " ":
        print()
        continue

    print("Letter:", ch)

    for i in range(1, n + 1):
       
        for j in range(1, 2*n if ch in ("A", "V") else n + 1):

            if ch == "A":
                if (i+j==n+1) or j-i == n-1 or (i==half and half <= j < n+half):

                    print("*", end=" ")
                else:
                    print(" ", end=" ")

            elif ch == "B":
                if (i==1 and j==n)or (i==half and j==n) or (i==n and j==n):
                         print(' ',end='')
                elif i==1 or j==1 or i==n or j==n or i==half:
                         print('*',end=' ')
                
                else:
                     print(" ", end=" ")

            elif ch == "C":
                 if (i==1 and j==1)or (j==1 and i==n):
                      print(' ',end=' ')
                 elif i==1 or j==1 or i==n:
                      print(' *',end=' ')
                 else:
                    print(' ',end=' ')

            elif ch == "D":
                if (i==1 and j==n) or (i==n and j==n):
                       print(' ',end='')
                elif i==1 or j==1 or i==n or j==n:
                       print('*',end='')
                else:
                     print(' ',end='')

            elif ch == "E":
                if i==1 or j==1 or i==n or (i==half and j<n):
                     print('*',end='')
                else:
                    print('',end='')
                

            elif ch == "F":
               if i==1 or j==1 or (i==half and j<n):
                      print('*',end='')
               else:
                    print('',end='')

            elif ch == "G":
                if i==1 or j==1 or i==n or (j==n and i>=half) or (i==half and j>=half):
                      print('*',end=' ')
         
         
                else:
                    print(' ',end=' ')
                

            elif ch == "H":
                if j==1 or j==n or i==half:
                     print('*',end=' ')
                else:
                     print(' ',end=' ')
               

            elif ch == "I":
               if i==1 or i==n or j==half:
                     print('*',end=' ')
               else:
                    print(' ',end=' ')

            elif ch == "J":
                if i==1 or j==half or (i==n and j<=half):
                       print('*',end=' ')
                else:
                    print(' ',end=' ')
               

            elif ch == "K":
                if j==1 or i+j==half+1 or i-j==half-1:
                       print( '*',end= ' ')
                else:
                    print(' ',end= ' ')
                

            elif ch == "L":
                 if j==1 or i==n:
                     print('*',end=' ')
                 else:
                      print(' ', end= ' ')
                

            elif ch == "M":
                if j==1 or j==n or (i==j and i+j<=n+1)or (i+j==n+1 and i<=half):
                       print('*',end=' ')
                else:
                     print(' ',end= ' ')
               

            elif ch == "N":
                 if j==1 or j==n or i==j:
                      print('*',end= ' ')
                 else:
                    print(' ',end= ' ')
                

            elif ch == "O":
                if i==1 or i==n or j==1 or j==n:
                      print('*',end= ' ')
                else:
                     print(' ',end= ' ')
               

            elif ch == "P":
                if i==1 or j==1 or i==half or (j==n and i<=half):
                      print('*',end=' ')
                else:
                     print(' ',end= ' ')
                

            elif ch == "Q":
                if i==j and i>half:
                    print('*',end =' ')
                elif i==1 or j==1 or i==n or j==n:
                     print(' ',end= ' ')
                elif i==2 or j==2 or i==n-1 or j==n-1:
                     print('*',end=' ')
                else:
                   print(' ',end=' ')
                
            elif ch == "R":
                if j== half or (i==1 and j>=half) or (j==n and i<=half) or (i==half and j>=half)or (i==j and i>half):
                        print('*',end=' ')
                else:
                    print(' ',end= ' ')
                
            elif ch == "S":
                if i==1 or i==n or (j==1 and i<=half) or i==half or(j==n and i>half):
                        print('*',end= ' ')
                else:
                    print(' ',end= ' ')
               

            elif ch == "T":
                if i==1 or j==half:
                    print('*',end=' ')
                else:
                     print(' ', end= ' ')
  

            elif ch == "U":
                if j==1 or  i==n or j==n:
                    print('*',end = ' ')
                else:
                    print(' ',end= ' ')

            elif ch == "V":
                 if (i==j or i+j==2*n):
                       print('*',end=' ')
                 else:
                      print(' ',end=' ')
                

            elif ch == "W":
                 if j==1 or  j==n or (i+j==n+1 and j<=half)or (i==j and i>half):
                         print('*', end= ' ')
                 else:
                      print(' ',end= ' ')

            elif ch == "X":
                 if i==j or i+j==n+1:
                    print('*',end= ' ')
                 else:
                      print(' ',end=' ')

            elif ch == "Y":
               if (i==j and j<=n//2+1) or (i+j==n+1 and j>=n//2+1) or (j==n//2+1 and i>=n//2+1):
                       print('*',end=' ')
               else:
                    print(' ',end=' ')

            elif ch == "Z":
                if i == 1 or i == n or i + j == n + 1:
                    print("*", end=" ")
                else:
                    print(" ", end=" ")

            else:
                print(" ", end=" ")

        print()
    print()
