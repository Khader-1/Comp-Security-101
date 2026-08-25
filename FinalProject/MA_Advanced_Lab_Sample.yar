import "pe"

rule MA_Advanced_Lab_Sample_2026
{
    meta:
        author       = "Khader Khudair"
        description  = "Detects the MA Advanced Lab Go sample"
        sample_name  = "MA_Advanced_Lab_Sample.exe"
        md5          = "1AFF346C3A0DCF9CBFF9FAB0CB8A65C3"
        sha256       = "728DC58F77EA10CD6B1FA5407EAD6A8B93C3B38EA45549C2CFA1E6C8DE74AD84"
        architecture = "PE32 x86"
        compiler     = "Go 1.18+"

    strings:
        // unique identifiers and registry artifact
        $marker_sample   = "ADV-MA-2026-CHALLENGE"              ascii wide
        $marker_decoded  = "MA_ADV_LAB_MARKER_2026"             ascii wide
        $marker_campaign = "course-capstone"                    ascii wide
        $registry_key    = "SOFTWARE\\MA_Lab_Advanced"          ascii wide
        $registry_name   = "MA_Lab_Advanced"                    ascii wide

        // network configuration
        $net_host     = "lab-c2.local"                          ascii wide
        $net_endpoint = "http://127.0.0.1:8080/api/v2/checkin"  ascii wide
        $net_uri      = "/api/v2/checkin"                       ascii wide
        $net_agent    = "MA-Advanced-Lab/2.0"                   ascii wide

        // file-system artifacts
        $file_stage1  = "stage1.log"                            ascii wide
        $file_config  = "config.decoded"                        ascii wide
        $file_stage2  = "stage2.cache"                          ascii wide
        $file_child   = "child_process.txt"                     ascii wide
        $file_invoice = "Invoice_Q4_2026.pdf.exe.txt"           ascii wide
        $file_stream  = "ma_stream"                             ascii wide

    condition:
        uint16(0) == 0x5A4D and filesize < 10MB and
        ( 3 of ($marker*) or 4 of ($net*) or 2 of ($registry*) or 6 of ($file*)
          or (4 of ($net*) and 6 of ($file*)) )
}
