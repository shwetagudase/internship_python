 function f1 (n1,n2,n3){
    console.log('Inside f1()')
    console.log(`n1 - ${n1} ,n2- ${n2} , n3- ${n3}`)
 }

f1 (10,20,30)
f1(10, 20)
f1(10)
f1()
f1(11, 22, 33, 44, 55)


function f2() {
    console.log("f2 returns")
    // return 10
    // return 10.22
    // return false
    // return "sunbeam"
    return null
}

const res = f2()
console.log(`result - ${res} , typeof(result) - ${typeof (res)}`)