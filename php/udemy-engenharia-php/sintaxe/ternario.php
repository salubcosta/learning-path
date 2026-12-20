<?php

# condicao ? verdeiro : falso;

$idade = 20;

// if($idade >= 18){
//     echo "maior de idade";
// } else {
//     echo "menor de idade";
// }

echo ($idade >= 18) ? "maior de idade" : "menor de idade";
echo PHP_EOL;
echo $nome_nao_declarado ?? "usuário";
echo PHP_EOL;