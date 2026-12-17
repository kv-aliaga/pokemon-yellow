SFX_MissingNoHeader_3::
	channel_count 3
	channel 5, SFX_CryMissingNo_3_Ch5
	channel 6, SFX_CryMissingNo_3_Ch6
	channel 8, SFX_CryMissingNo_3_Ch8

SFX_CryMissingNo_3_Ch5:
	duty_cycle_pattern 3, 0, 2, 1
	square_note 8, 15, 0, 1984
	square_note 2, 0, 0, 0
	square_note 10, 14, 0, 1536
	square_note 15, 13, 1, 2016
	sound_ret

SFX_CryMissingNo_3_Ch6:
	duty_cycle_pattern 1, 2, 1, 0
	square_note 8, 12, 0, 1728
	square_note 2, 0, 0, 0
	square_note 10, 12, 0, 1920
	square_note 15, 10, 1, 1216
	sound_ret

SFX_CryMissingNo_3_Ch8:
	noise_note 8, 15, 0, 15
	noise_note 2, 0, 0, 0
	noise_note 10, 14, 0, 83
	noise_note 6, 15, 0, 31
	noise_note 13, 12, 1, 28
	sound_ret
