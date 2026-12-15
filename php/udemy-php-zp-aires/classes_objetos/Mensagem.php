<?php

namespace classes_objetos;

class Mensagem 
{
    public string $texto;
    public string $css;

    public function renderizar(): string
    {
        return $this->texto = "mensagem de teste";        
    }
}