mumbai ={"raj","parth","amit","sumit"}
pune = {"jay","amit","kunal","neha"}
goa = {"rajvi", "priya","amit","neha","krishna","raj"}

#find user who have attended all 3 events
attend = mumbai.intersection(pune).intersection(goa)
print(attend)

#find user who is present in mumbai and goa
attend = mumbai.intersection(goa)
print(attend)

#find user who is present in pune and goa
attend = pune.intersection(goa) 
print(attend)

#find user who is present in mumbai and goa but not in pune
attend = mumbai.intersection(goa).difference(pune)
print(attend)

#find user who is not presnt goa but mummbai and pune both
attend = mumbai.intersection(pune).difference(goa)
print(attend)

