<?php

include 'Mensagem.php';

// exemplo de uso do namespace
use classes_objetos\Mensagem as msg;

$msg = new msg();

// echo "<pre>";
// var_dump($msg);
// echo "</pre>";

echo $msg->renderizar();