const extension = document.getElementById('extension').value;
const brandname = document.getElementById('brandname').value;
const carname = document.getElementById('carname').value;
const imagecontainer = document.getElementById('carousel-inner');
const carouselIndicators = document.getElementById('carousel-indicators');
const specificationContainer = document.getElementById('specificationcontainer');
const specs = document.querySelectorAll('#hiddenspec');

console.log(extension, brandname, carname);

// Scratch Alogrithm to parse a json array string into array
// let seperate = [];
// let addedExtension = '';
// let finalextensions = [];
// let mod = extension.replace(/[^a-zA-Z0-9 ]/g, '')
// let modstring = [];
// console.log(mod);

// for(let i = 0; i < mod.length;i++){
//     if(mod[i] == ' '){
//         continue;
//     }else{
//         modstring.push(mod[i])
//     }
// }

// console.log(modstring);

// for(let i = 0;i < modstring.length; i++){
//     addedExtension += modstring[i];
//         if(addedExtension == 'jpg' || addedExtension == 'png' || addedExtension == 'jpeg' || addedExtension == 'svg' || addedExtension == 'jfif'){
//             finalextensions.push(addedExtension);
//             addedExtension = '';
//         }else{
//             continue;
//         }
// }

// console.log(finalextensions); 
// console.log(extension);
const exarr = JSON.parse(extension);

console.log(exarr);

for(let i = 0; i < exarr.length; i++){
    let imagebox = document.createElement('div')
    let image = document.createElement('img');
    if (i == 0){
        imagebox.className = 'carousel-item active';
        carouselIndicators.innerHTML += `<button type="button" data-bs-target="#carouselExampleIndicators" data-bs-slide-to="${i}" class="active" aria-current="true" aria-label="Slide ${i + 1}"></button>`
    }else{
        imagebox.className = 'carousel-item';
        carouselIndicators.innerHTML += `<button type="button" data-bs-target="#carouselExampleIndicators" data-bs-slide-to="${i}" aria-label="Slide ${i + 1}"></button>`
    }
    image.src = `/static/Images/uploads/${brandname}/${carname}/${i + 1}.${exarr[i]}`
    image.className = 'd-block w-100'
    image.alt = `${carname} image ${1 + i}`
    imagebox.appendChild(image)
    imagecontainer.appendChild(imagebox);

}

const specifications = ['Calender', 'CarType', 'Engine', 'Fuel', 'Transmission', 'Year', 'Price', 'Door', 'Seat', 'Color', 'Mileage']
let cylinders = specs[14].value;
let cc = specs[15].value;
console.log(cylinders, cc);

for(let i = 0; i < specs.length; i++){
    let specdiv = document.createElement('div');
    let image = document.createElement('img');
    let header = document.createElement('p');
    let desc = document.createElement('p');
    if(i == 13){
        specdiv.className = 'spec';
        specdiv.id = 'IndiviSpec';
        image.src = `/static/Images/website/specification-icons/${specs[i].className}.svg`
        header.className = 'specheader';
        header.innerHTML = specs[i].className;
        desc.innerHTML = `${specs[i].value}, ${cylinders} Cylinders, ${cc} CC`;
        specdiv.appendChild(image);
        specdiv.appendChild(header);
        specdiv.appendChild(desc);
        specificationContainer.appendChild(specdiv);
        break;
    }else{
    specdiv.className = 'spec';
    specdiv.id = 'IndiviSpec';
    image.src = `/static/Images/website/specification-icons/${specs[i].className}.svg`
    header.className = 'specheader';
    header.innerHTML = specs[i].className;
    desc.innerHTML = specs[i].value;
    specdiv.appendChild(image);
    specdiv.appendChild(header);
    specdiv.appendChild(desc);
    specificationContainer.appendChild(specdiv);
    }
}



// <div class="carousel-item active">
//                 <img src="..." class="d-block w-100" alt="...">
//               </div>
//               <div class="carousel-item">
//                 <img src="..." class="d-block w-100" alt="...">
//               </div>
//               <div class="carousel-item">
//                 <img src="..." class="d-block w-100" alt="...">
//               </div>

// for(let i = 0; i< extension.length; i++){
//     let seperate = []
//     let addedExtension = '';    
//     let conquerExtension = [];
//     console.log(mod);
//         for(j = 0; j < mod.length; j++){
//             if(mod[j] == ' '){
//                 continue;
//             }else{
//                 seperate.push(mod[j])
//             }
//         }
//     for(let k = 0;k < seperate.length;k++){
//         addedExtension += seperate[k];
//         if(addedExtension == 'jpg' || addedExtension == 'png' || addedExtension == 'jpeg' || addedExtension == 'svg' || addedExtension == 'jfif'){
//             conquerExtension.push(addedExtension);
//             addedExtension = '';
//         }else{
//             continue;
//         }
//     }
//     console.log(seperate);
//     console.log(conquerExtension[0]);
//     let box = document.createElement('img')
//     box.src = `/static/Images/uploads/${brand[i].value}/${carFolder[i].value}/1.${conquerExtension[0]}`
//     // box.src = `{{url_for('Static', filename='Images/uploads/${brand[i].value}/${carFolder[i].value}/1.${conquerExtension[0]}'}}`
//     productcard[i].appendChild(box);
//     console.log(productcard.length);
//     // productcard[i].innerHTML += `<img src="{{url_for('static', filename='Images/uploads/' + i[1] + '/' + i[0] + '/' + '1.' + ${conquerExtension[0]})}}" alt=""><h6>{{ i[16] }}</h6><p>{{ i[1] }}</p><button><a href="{{ '/products/%s' %i[0] }}">Click HERE</a></button>`
// }