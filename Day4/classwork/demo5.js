function add(n1,n2){
    console.log(`addition - ${n1+n2}`)
}

const myadd = add
add(10,20)
myadd(11,22)
console.log(`typeof(myadd)- ${typeof(myadd)}`)
console.log(`myadd - ${myadd}`)