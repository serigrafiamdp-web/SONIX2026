SONIX 2.0 TEST08A - Instrument selection (experimental)
Based on TEST07A + 120 patches.
Keyboard screen or Instruments screen: numeric keypad + / - cycles 140 instrument files, wrapping at the ends. The first + selects 001; first - selects the last. Selection index follows the shortcut/Program Change, not manual menu loads.
MIDI CH1 Program Change C0 00..7F: wire value 0 selects 001, 119 selects 120, 120..127 select eight originals. No CC or Bank Select. Latest pending Program Change is applied in main screen event loop, outside MIDI parsing. Send Program Change before notes (allow time for loading from disk). Do not send while a file requester is open.
Only Sonix.code, Keyboard and MIDI.kybd are changed. No runtime validation yet. Keep TEST07A backup.
