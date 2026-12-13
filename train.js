/* TASK E:
Shunday function tuzing, u bitta string argumentni qabul qilib
osha stringni teskari qilib return qilsin.
MASALAN: getReverse("hello") return qilsin "olleh"
*/

/* Fikrlab olsak :
1 - kiritlgan sozni harflarga bolib chiqsak 
2- keyin reverse qilsak
3- qayta join qip qoyamiz 
*/

function getReverse(a) {
    if(typeof a !== "string") {
        
        return "Kiritilgan soz string typeda emas !" ;
    } else {
         let harflar = a.split("");

        harflar.reverse();


        let result = harflar.join("");

        return result; 


    }

}

 const a = "Rubob"; 
 const b = 1234 ;         // Ismoil aka sozni shu yerga kiriting
console.log(getReverse(a));
console.log(getReverse(b));
