<?php

$nivel_acesso = "admin";

switch($nivel_acesso){
    case "admin":
        echo "tipo de acesso: admin";
        break;
    case "usuario":
        echo "tipo de acesso: usuário";
        break;
    case "convidado":
        echo "tipo de acesso: convidado";
        break;
    default:
        echo "nível de acesso não identificado";
        break;
}