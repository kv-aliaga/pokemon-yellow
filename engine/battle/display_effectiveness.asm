DisplayEffectiveness:
	ld a, [wDamageMultipliers]
	and EFFECTIVENESS_MASK
	ret z
	cp EFFECTIVE
	ret z
	ld hl, MegaEffectiveText
	cp QUADRUPLE_EFFECTIVE
	jr z, .done
	ld hl, BarelyEffectiveText
	cp QUARTER_EFFECTIVE
	jr z, .done
	ld hl, SuperEffectiveText
	cp EFFECTIVE
	jr nc, .done
	ld hl, NotVeryEffectiveText
.done
	jp PrintText

MegaEffectiveText:
	text_far _MegaEffectiveText
	text_end

BarelyEffectiveText:
	text_far _BarelyEffectiveText
	text_end

SuperEffectiveText:
	text_far _SuperEffectiveText
	text_end

NotVeryEffectiveText:
	text_far _NotVeryEffectiveText
	text_end
