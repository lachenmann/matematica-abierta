-- Only loaded by the opt-in lean-local preview profile.
function RawBlock(block)
  if block.format ~= "html" or not block.text:match("^%s*<iframe[%s>]") then
    return nil
  end

  block.text = block.text:gsub(
    'src="https://live%.lean%-lang%.org/(%?mobile=true#code=[^"]+)"',
    'src="http://127.0.0.1:4340/%1"',
    1
  )
  return block
end
