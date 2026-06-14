# Breaking out of loops
#
# The Python break keyword can be used to prematurely terminate a loop when a
# specified condition is met. The break statement is situated inside the loop
# statement block and is preceded by a test expression. When the test returns True,
# the loop ends immediately and the program proceeds on to the next task. For
# example, in a nested inner loop it proceeds to the next iteration of the outer loop.

# Start a new Python script with a statement creating a loop that iterates three times
for i in range(1,4):
  # Next, add an indented statement creating a “nested” inner loop that also iterates three times
  for j in range(1,4):
    # Now, insert this break statement at the very beginning of the inner loop block, to break out of the inner loop – 
    # then save the file and run the program once more:
    if i==2 and j==1:
      print('Break inner loop at i=2 j=1')
      break
    # Now, add a further-indented statement in the inner loop to display the counter numbers (of 
    # both the outer loop and the inner loop) on each iteration of the inner loop
    print('Running i=',i,'j=',j)

# Save the file in your scripts directory, then open a Command Prompt window there and run this program – 
# to see the counter values on each loop iteration

# Note: Compare these nested for loops with the nested while loops example here.
