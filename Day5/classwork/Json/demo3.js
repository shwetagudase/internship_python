function Student(name,age){
    this.name=name
    this.age=age
}
const s1 = new Object()
s1.name="yash"
s1.age=19
console.log(s1)


const s2 = new Student("Anil", 35)
console.log(s2)

const s3 = new Student("Mukesh", 30)
s3["Mobile number"]=9876543210
s3.email="mukesh@gmail.com"
console.log(s3)
