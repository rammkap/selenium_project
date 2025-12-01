rule detect_multiple_tests{
    strings:
        $a = "TEEEEEEEEEEEEEEEST_HELLO"
        $b = "TEEEEEEEEEEEEEEEST_GOODBYE"
    condition:
        any of them
}