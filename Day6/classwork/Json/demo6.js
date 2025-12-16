const arr=[10,20,30,40,50]
console.log(arr)

const arr1=["apple","mango","banana","Kivi"]
console.log(arr1)

const arr2=[function (n1,n2) {return n1+n2},function(n1,n2) { return n1 -n2}]
console.log(arr2)
console.log(arr2[0])
console.log(arr2[0](10,20))

const arr3=[{name :"Anil",age : 34},{name:"Mukesh",age:35},{name:"Ramesh",age:37}]
arr3[1].mobile="9876543210"
arr3[1]["Email id"]="mukesh@gmail.com"
console.log(arr3)