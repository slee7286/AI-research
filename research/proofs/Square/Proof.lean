import Square.Statement

theorem Square.result : Square.claim := by
  intro R _ _ _ x
  exact sq_nonneg x
