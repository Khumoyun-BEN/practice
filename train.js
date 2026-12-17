/* TASK K:
Shunday function yozing, u string qabul qilsin va string ichidagi
unli harflar sonini qaytarsin.
MASALAN: countVowels("string") return 1;
*/

/*
    kotni bir joyga qoyib fikrlasak

    matndagi har bir belgini solishtirish kerak
    katta kichik harflarni bir hil qivolish kerak - .toLowerCase() demak
    includes dan foydalanamiz
*/
// Yechim


function countVowels(soz) {
  let count = 0;
  let unlilar = "aeiou";                   // barcha unlilar bitta joyda

  for (let i = 0; i < soz.length; i++) {
     let harf = soz[i].toLowerCase(); 
     
    if (unlilar.includes(harf)) {   // harf shu matn ichida bormi?
      count++;
    } 
  }  if (count === 0) {
    return "unli tovush topilmadi";
  }

  return count;
}

console.log(countVowels("stringcha"));     
console.log(countVowels("salom berdik"));      
console.log(countVowels("APPLE"));







/* TASK F:
Yagona string argumentga ega findDoublers nomli function tuzing
Agar stringda bittadan ortiq bir xil harflar ishtirok etgan bo'lsa
true yokida false natija qaytarsin.
MASALAN: findDoublers("hello"); natija true qaytadi.
*/

/*
    kotni bir joyga qoyib oylanamiz

    https://stackoverflow.com/questions/25356825/difference-between-string-indexof-and-string-lastindexof

    indexof() - chap tarafdan arraylar indexini qidiradi
    lastindexof() - ong tarafdan qidiradi

    demak : chap va ong tarafdan qidirilganda indexlari bir xil bolsa true chiqishi kerak

    har bir element indexini length orqali tekshiriib chiqish kere
*/

/*
    function findDoublers(soz) {
        
        if(typeof soz !== "string") {
            return "kiritilgan so'z string type da emas !";
        } else {

            for(let i = 0; i < soz.length; i++) {
                let harf = soz[i];
            
                if( soz.indexOf(harf) !== soz.lastIndexOf(harf) ) {
               
                    return true;
            } 

          }

            return false;
            
        }
        
        
     }
              
    

    console.log(findDoublers("vo jab"));
    console.log(findDoublers("vo ajabo"));
    console.log(findDoublers("assalom"));
    console.log(findDoublers("hello"));




*/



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

/*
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

*/
