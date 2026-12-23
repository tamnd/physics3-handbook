---
title: Lời giải
source: content/T1-thermal-physics/07-the-second-law/solutions.md
source_hash: "aaf74bda"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sdl-ready
1. $Q_\mathrm{c} = 500 - 150 = \qty{350}{J}$, và $\eta = 150/500 = 0{,}30$.
2. $\eta_\mathrm{C} = 1 - 300/450 = 0{,}333$.
3. Theo @eq:eng-carnot-ratio, $Q_\mathrm{c} = 900 \times 300/450 = \qty{600}{J}$.
4. Theo @eq:hwk-isothermal-work, công khí nhận là $0{,}10 \times 8{,}314 \times 300 \times \ln 2 = \qty{173}{J}$. Nội năng của khí không đổi, nên khí nhả ra \qty{173}{J} nhiệt.
5. Động năng là $\tfrac12 \times 2{,}0 \times 3{,}0^2 = \qty{9.0}{J}$. Ma sát biến nó thành nhiệt trong khối và trong sàn.
:::

::: answer chk:sdl-irreversible
1. Ma sát ở phanh. Động năng cuối cùng thành nhiệt trong đĩa phanh, má phanh và không khí.
2. $(0{,}30 \times 60 + 0{,}10 \times 20)/0{,}40 = \qty{50}{°C}$. Không: hỗn hợp không bao giờ tự tách lại thành nước ấm và nước mát.
3. $0{,}20 \times 8{,}314 \times 300 \times \ln 3 = \qty{548}{J}$.
4. Không. Ma sát biến một phần công thành nhiệt, và không lần nén theo chiều ngược nào trả lại được. Chậm thôi thì chưa đủ.
:::

::: answer chk:sdl-statements
1. Nó vi phạm nguyên lí thứ hai, theo dạng của Kelvin, và tuân theo nguyên lí thứ nhất, vì vào \qty{1000}{J} thì ra \qty{1000}{J}.
2. Khí không trở về trạng thái ban đầu: cuối cùng nó có thể tích lớn hơn. Biến nhiệt thành công không phải kết quả duy nhất, nên quá trình không phải là chu trình mà phát biểu Kelvin cấm.
3. Tủ lạnh cần công từ bên ngoài, nên chuyển nhiệt không phải kết quả duy nhất của nó.
4. C nhận \qty{10}{J} công và nhả $75 + 10 = \qty{85}{J}$ cho nguồn nóng. Nguồn nóng mất $100 - 85 = \qty{15}{J}$, nguồn lạnh không thay đổi, và cặp máy sinh công $25 - 10 = \qty{15}{J}$. Nhiệt vẫn thành công mà không có kết quả nào khác, trái với Kelvin.
:::

::: answer chk:sdl-carnot-theorem
1. $\eta_\mathrm{C} = 1 - 300/500 = 0{,}40$. Giá trị 0,45 được tuyên bố cao hơn giới hạn ấy, nên không thể có.
2. Bằng nhau, đều là $1 - T_\mathrm{c}/T_\mathrm{h}$, theo phần (b) của định lí Carnot.
3. Theo @eq:sdl-fridge-limit, $270/(300 - 270) = 9{,}0$, nên nhiều nhất là \qty{9.0}{J}.
4. X lấy \qty{100}{J}, sinh công \qty{20}{J} và nhả \qty{80}{J} cho nguồn lạnh. Chạy ngược với \qty{20}{J}, R nhả $20/0{,}25 = \qty{80}{J}$ cho nguồn nóng và lấy \qty{60}{J} từ nguồn lạnh. Nguồn nóng mất \qty{20}{J} và nguồn lạnh nhận \qty{20}{J}: nhiệt chảy từ nóng sang lạnh, điều được phép.
:::

::: answer chk:sdl-thermodynamic-temperature
1. $T = 273{,}16 \times 500/300 = \qty{455.3}{K}$.
2. Với động cơ thuận nghịch, theo định lí Carnot, tỉ số các nhiệt lượng chỉ phụ thuộc vào hai nguồn nhiệt. Động cơ thật có hao phí, và tỉ số của nó còn phụ thuộc vào chính động cơ, nên mỗi động cơ sẽ cho một số đọc khác.
3. Bậc nhiệt độ là $400 \times 25/100 = \qty{100}{K}$, nên các nguồn ở 300, 200 và \qty{100}{K}. Chuỗi chứa ba động cơ, và động cơ thứ tư sẽ cần nguồn lạnh ở \qty{0}{K}.
4. Chúng chỉ khớp nhau trong giới hạn nạp khí loãng. Phải lấy số đọc ở nhiều mức nạp khác nhau rồi kéo về mức nạp bằng không, như ở @sec:tem-gas-thermometer.
:::

::: answer chk:sdl-peltier-lab
1. $1{,}206^2/3{,}3 = \qty{0.441}{W}$ ở phút 0, và $0{,}707^2/3{,}3 = \qty{0.151}{W}$ ở phút 10.
2. Một phần nhiệt lượng cốc mất đi vào không khí chứ không vào mô-đun. Không hiệu chỉnh thì $\Phi_\mathrm{h}$ quá lớn, và hiệu suất ra quá nhỏ.
3. Nhiệt dẫn qua các khối bán dẫn từ mặt nóng sang mặt lạnh, qua một độ chênh hữu hạn. Dòng điện làm nóng điện trở của các khối. Các chỗ tiếp xúc với cốc và tấm tản nhiệt thêm nhiệt chảy qua độ chênh.
4. Khi đó mô-đun chuyển nhiệt từ bát vào cốc, nên cốc ấm lên và bát lạnh đi. Không định luật nào bị vi phạm: nguồn điện thực hiện công, và mô-đun là một bơm nhiệt.
:::

## Bài tập

::: answer exr:sdl-sort
(a) Không thuận nghịch, do ma sát. (b) Thuận nghịch, trong giới hạn. (c) Không thuận nghịch, do sự trộn lẫn. (d) Thuận nghịch.
:::

::: solution exr:sdl-sort
(a) Ma sát biến động năng của cuốn sách thành nhiệt, và nhiệt không bao giờ tự gom lại để đẩy cuốn sách về. (b) Pit-tông không cọ xát, và nhiệt đi qua một độ chênh tiến tới không, nên đây là giới hạn thuận nghịch của @sec:sdl-irreversible. (c) Đường tan khắp cốc trà và không bao giờ gom lại thành cục. (d) Không có ma sát và không có không khí, chuyển động xuôi và ngược như nhau.
:::

::: answer exr:sdl-tea-work
(a) \qty{6.80}{kJ}. (b) Khoảng \qty{1.15}{km}. (c) Năng lượng phân tán giữa các phân tử, và không quá trình nào tự gom nó lại thành công.
:::

::: solution exr:sdl-tea-work
(a) Ở đây $T_1 = \qty{353.15}{K}$ và $T_0 = \qty{293.15}{K}$, với $\ln(353{,}15/293{,}15) = 0{,}18621$. Biểu thức trong ngoặc của @eq:sdl-max-work là $60 - 293{,}15 \times 0{,}18621 = \qty{5.413}{K}$, nên $W_\mathrm{max} = 0{,}30 \times 4186 \times 5{,}413 = \qty{6.80}{kJ}$. Trà nhả ra $0{,}30 \times 4186 \times 60 = \qty{75.3}{kJ}$ nhiệt. (b) $h = 6800/(0{,}60 \times 9{,}81) = \qty{1155}{m}$. (c) Muốn lấy công ấy, bạn cần một động cơ giữa trà và căn phòng. Riêng cốc trà thì chỉ nhả nhiệt vào không khí, một dòng nhiệt không thuận nghịch qua độ chênh hữu hạn. Năng lượng của trà đi vào chuyển động hỗn loạn của các phân tử không khí, và phát biểu Kelvin cấm gom nó lại thành công của một cú nhảy.
:::

::: answer exr:sdl-undo-more
(a) Không thay đổi: $\Delta U = 0$ và khí vẫn ở \qty{290}{K}. (b) \qty{1.32}{kJ}. (c) Nó đi ra môi trường xung quanh dưới dạng nhiệt.
:::

::: solution exr:sdl-undo-more
(a) Khí không sinh công, vì nó không đẩy vật gì, và trong thời gian ngắn của sự giãn nở không có nhiệt chảy vào. Vậy $\Delta U = 0$, và với khí lí tưởng nhiệt độ vẫn là \qty{290}{K}. (b) Công nhỏ nhất là công của một lần nén đẳng nhiệt chậm, theo @eq:hwk-isothermal-work: $0{,}50 \times 8{,}314 \times 290 \times \ln 3 = \qty{1324}{J}$. (c) Nội năng của khí không đổi, nên toàn bộ \qty{1.32}{kJ} đi ra bể hay căn phòng dưới dạng nhiệt.
:::

::: answer exr:sdl-lamp
(a) Không. (b) Phát biểu Kelvin. (c) Một vật lạnh hơn để nhả nhiệt cho.
:::

::: solution exr:sdl-lamp
(a) Nếu nó lấy \qty{5}{W} nhiệt từ không khí và cho ra \qty{5}{W} ánh sáng thì năng lượng cân bằng. (b) Nó sẽ biến nhiệt từ một nguồn nhiệt duy nhất, căn phòng, thành công mà không có kết quả nào khác. Kelvin cấm điều đó. (c) Có một nguồn lạnh, như mặt đất trong ngày đông hay một bát nước đá, nó có thể chạy như một động cơ nhiệt. Khi đó nó nhả một phần nhiệt cho vật lạnh và chỉ biến một phần nhiệt lượng thành công.
:::

::: answer exr:sdl-kelvin-to-clausius
(a) $40 + 60 = 100$, nên F tuân theo nguyên lí thứ nhất. (b) Nguồn nóng nhận \qty{60}{J}, nguồn lạnh mất \qty{60}{J}, và công thực bằng không. (c) Phát biểu Clausius.
:::

::: solution exr:sdl-kelvin-to-clausius
(a) F nhận \qty{40}{J} công và \qty{60}{J} nhiệt, và nhả ra \qty{100}{J}. (b) Nguồn nóng mất \qty{40}{J} cho K và nhận \qty{100}{J} từ F, tức nhận thêm \qty{60}{J}. Nguồn lạnh mất \qty{60}{J} cho F. Toàn bộ công của K đi vào F. (c) Cặp máy chuyển \qty{60}{J} từ lạnh sang nóng mà không có kết quả nào khác, trái với Clausius. Đây là nửa sau của @der:sdl-equivalence: cỗ máy trái với Kelvin, ghép với một tủ lạnh, cho ra cỗ máy trái với Clausius.
:::

::: answer exr:sdl-claims
(a) 0,30, 0,45 và 0,40. (b) Động cơ c. (c) Động cơ b. (d) Động cơ a.
:::

::: solution exr:sdl-claims
(a) $\eta = W/Q_\mathrm{h}$ cho $300/1000 = 0{,}30$, $450/1000 = 0{,}45$ và $400/1000 = 0{,}40$. (b) Động cơ c cho ra $400 + 700 = \qty{1100}{J}$ khi nhận vào \qty{1000}{J}, nên nó tạo ra năng lượng. (c) Hiệu suất Carnot là $1 - 300/500 = 0{,}40$. Động cơ b cân bằng năng lượng, nhưng $0{,}45 > 0{,}40$. (d) Động cơ a qua được cả hai phép thử, với $0{,}30 < 0{,}40$.
:::

::: answer exr:sdl-theorem-numbers
(a) 0,50. (b) R nhận \qty{60}{J} công và \qty{60}{J} nhiệt từ nguồn lạnh, và nhả \qty{120}{J} cho nguồn nóng. (c) \qty{20}{J} từ lạnh sang nóng, trái với Clausius.
:::

::: solution exr:sdl-theorem-numbers
(a) $\eta_\mathrm{R} = 1 - 300/600 = 0{,}50$. (b) X sinh công \qty{60}{J} và nhả \qty{40}{J} cho nguồn lạnh. Chạy ngược với \qty{60}{J} công, R nhả $60/0{,}50 = \qty{120}{J}$ cho nguồn nóng và lấy $120 - 60 = \qty{60}{J}$ từ nguồn lạnh. (c) Nguồn nóng mất \qty{100}{J} và nhận \qty{120}{J}. Nguồn lạnh nhận \qty{40}{J} và mất \qty{60}{J}. Vậy \qty{20}{J} đi từ lạnh sang nóng mà không có công thực, trái với Clausius. Đó là lượng nhận thêm $Q_\mathrm{h}(\eta_\mathrm{X}/\eta_\mathrm{R} - 1) = 100 \times (0{,}60/0{,}50 - 1)$ của @thm:sdl-carnot.
:::

::: answer exr:sdl-two-stage
(a) 0,333 và 0,25. (b) 0,50. (c) Tích của hai tỉ số $Q_\mathrm{c}/Q_\mathrm{h}$ là $T_3/T_1$.
:::

::: solution exr:sdl-two-stage
(a) $\eta_\mathrm{A} = 1 - 400/600 = 0{,}333$ và $\eta_\mathrm{B} = 1 - 300/400 = 0{,}25$. (b) Với mỗi jun A nhận vào, nó nhả $400/600$ jun cho B, và B nhả $300/400$ lượng ấy cho nguồn lạnh. Tức là $0{,}667 \times 0{,}75 = 0{,}50$ jun, nên $\eta = 0{,}50$, bằng $1 - 300/600$. (c) Với các nhiệt độ $T_1 > T_2 > T_3$, cặp máy nhả ra $(T_2/T_1)(T_3/T_2) = T_3/T_1$ của mỗi jun. Hiệu suất của nó là $1 - T_3/T_1$, hiệu suất Carnot giữa hai nhiệt độ ngoài cùng. Bước lập luận của @der:sdl-ratio dùng đúng điều này.
:::

::: answer exr:sdl-fridge-limits
(a) 15,4 và 6,4. (b) \qty{7.8}{W}. (c) Độ chênh nhiệt độ lớn hơn làm giới hạn thấp hơn.
:::

::: solution exr:sdl-fridge-limits
(a) Với tủ lạnh, $277/(295 - 277) = 277/18 = 15{,}4$. Với ngăn đá, $255/(295 - 255) = 255/40 = 6{,}4$. (b) Nó cần ít nhất $50/6{,}375 = \qty{7.8}{W}$. (c) Giới hạn của @eq:sdl-fridge-limit giảm khi độ chênh tăng. Mỗi jun nhiệt lấy ra khỏi tủ đông cần nhiều công hơn so với lấy ra khỏi tủ lạnh, và máy thật cũng theo xu hướng ấy.
:::

::: answer exr:sdl-bath-work
(a) \qty{418.6}{kJ}. (b) \qty{61.9}{kJ}. (c) 0,148, hơn một nửa hiệu suất Carnot lúc đầu, 0,268, một chút.
:::

::: solution exr:sdl-bath-work
(a) $Q = 1{,}0 \times 4186 \times 100 = \qty{418.6}{kJ}$. (b) Với $T_1 = \qty{373.15}{K}$ và $T_0 = \qty{273.15}{K}$, $\ln(373{,}15/273{,}15) = 0{,}31196$. Biểu thức trong ngoặc của @eq:sdl-max-work là $100 - 273{,}15 \times 0{,}31196 = 100 - 85{,}21 = \qty{14.79}{K}$, nên $W_\mathrm{max} = 4186 \times 14{,}79 = \qty{61.9}{kJ}$. (c) $61{,}9/418{,}6 = 0{,}148$. Hiệu suất Carnot bắt đầu từ $1 - 273{,}15/373{,}15 = 0{,}268$ và giảm về không, nên tỉ lệ ấy hơn một nửa hiệu suất ban đầu một chút.
:::

::: hint exr:sdl-two-cups
Với động cơ thuận nghịch, $\delta Q_1/T_1 = \delta Q_2/T_2$. Cốc nóng nhả $\delta Q_1 = -mc\,\mathrm{d}T_1$ và cốc lạnh nhận $\delta Q_2 = mc\,\mathrm{d}T_2$. Vậy $\mathrm{d}T_1/T_1 + \mathrm{d}T_2/T_2 = 0$. Công bằng nhiệt lượng cốc nóng nhả ra trừ đi nhiệt lượng cốc lạnh nhận vào.
:::

::: answer exr:sdl-two-cups
(b) $T_\mathrm{f} = \sqrt{353{,}15 \times 293{,}15} = \qty{321.75}{K}$, tức \qty{48.6}{°C}. Công là $mc\,(T_1 + T_2 - 2T_\mathrm{f}) = 0{,}20 \times 4186 \times 2{,}79 = \qty{2.34}{kJ}$. (c) Công ấy đã rời khỏi nước, nên trong nước còn lại ít năng lượng hơn.
:::

::: answer exr:sdl-chain-program
(a) \qty{6852}{J}, \qty{7493}{J} và \qty{7556}{J}. (b) Giới hạn là \qty{7563}{J}. (c) Khoảng 10 lần.
:::

::: solution exr:sdl-chain-program
(a) Gói `examples/T1/cycle` làm phần (a), và các phép kiểm thử của nó kiểm tra những con số dưới đây. `Chain` lấy nhiệt lượng của mỗi bậc ở đáy bậc, còn `MaxWork` là @eq:sdl-max-work.

```go file=examples/T1/cycle/maxwork.go region=maxwork
// Chain cools the cup to the room through n reversible engines. Each takes
// the heat of one equal step of temperature, at the bottom of its step, since
// heat flows into it only from warmer water. Each gives the rest to the room.
// It returns the total work, in J.
func Chain(n int) float64 {
    h := (CupT - RoomT) / float64(n)
    w := 0.0
    for i := 0; i < n; i++ {
        t := RoomT + float64(i)*h
        q := CupMass * CupC * h
        w += q * (1 - RoomT/t)
    }
    return w
}

// MaxWork is the integral of eq:sdl-max-work, the limit of Chain for large n.
func MaxWork() float64 {
    return CupMass * CupC * ((CupT - RoomT) - RoomT*math.Log(CupT/RoomT))
}
```

Với $n = 10$, 100 và 1000, chuỗi cho \qty{6852}{J}, \qty{7493}{J} và \qty{7556}{J}. (b) Giới hạn là \qty{7563}{J}. Mỗi động cơ lấy nhiệt ở đáy bậc của nó, thấp hơn nước cấp nhiệt cho nó một chút, nên mỗi động cơ kém mức tốt nhất một chút. Đó là nhiệt chảy qua một độ chênh hữu hạn, và chuỗi mất công vì nó. (c) Phần thiếu hụt là \qty{711}{J}, \qty{70.7}{J} và \qty{7.06}{J}, nên nó giảm 10 lần mỗi khi $n$ tăng gấp mười. Chuỗi càng mịn càng mất ít, và chỉ một chuỗi vô tận các bước thuận nghịch mới đạt tới giới hạn.
:::

::: answer exr:sdl-nitrogen
(a) \qty{77.36}{K}. (b) 0,717. (c) Không dùng được nitơ, vì nó hoá lỏng ở đó, nhưng nhiệt kế heli thì dùng được.
:::

::: solution exr:sdl-nitrogen
(a) Theo @eq:sdl-thermodynamic-temperature, $T = 273{,}16 \times 283{,}2/1000 = \qty{77.36}{K}$. (b) $\eta = 1 - 283{,}2/1000 = 0{,}717$. (c) Nitơ sôi ở nhiệt độ này, nên khí nitơ khác xa khí lí tưởng, và trong bầu nhiệt kế sẽ có chất lỏng. Heli vẫn là khí tới khoảng \qty{4}{K}, nên nhiệt kế khí heli đo được \qty{77}{K}, và nó khớp với động cơ.
:::

::: answer exr:sdl-chain-steps
(a) \qty{100}{K}. (b) 500, 400, 300, 200 và \qty{100}{K}, với 250, 200, 150, 100 và \qty{50}{J}. (c) Năm động cơ.
:::

::: solution exr:sdl-chain-steps
(a) Mỗi động cơ hạ nhiệt độ đi $T_\mathrm{h} w/Q_\mathrm{h} = 600 \times 50/300 = \qty{100}{K}$. (b) Nhiệt lượng ở mỗi nguồn là $Q_\mathrm{h} T/T_\mathrm{h} = T/2$, tính bằng jun khi $T$ tính bằng kelvin. Vậy các nguồn ở 500, 400, 300, 200 và \qty{100}{K} nhận 250, 200, 150, 100 và \qty{50}{J}. (c) Năm động cơ đi tới \qty{100}{K}. Động cơ thứ sáu sẽ lấy \qty{50}{J} ở đó và cho ra toàn bộ dưới dạng công, với nguồn lạnh ở \qty{0}{K}, trái với Kelvin. Vậy chuỗi chứa năm động cơ.
:::

::: hint exr:sdl-thomson-1848
Ở phần (b), công cho mỗi đơn vị nhiệt trong một bậc $\mathrm{d}T$ là $\mathrm{d}T/T$, và thang đo đòi hỏi công ấy bằng một hằng số nhân với $\mathrm{d}\theta$. Hãy lấy tích phân.
:::

::: answer exr:sdl-thomson-1848
(b) $\theta = a\ln T + b$. (c) $\theta = 100\ln(T/273{,}15)/\ln(373{,}15/273{,}15)$, nên $\theta = 416$ ở \qty{1000}{K}. Độ không tuyệt đối nằm xa vô tận ở phía dưới, khi $\theta \to -\infty$.
:::

::: answer exr:sdl-lab-minute7
(a) \qty{23.55}{W}, nên $\Phi_\mathrm{h} = \qty{18.78}{W}$. (b) \qty{0.209}{W} và 0,0111. (c) 0,134. Mô-đun đạt 0,083 giới hạn ấy, gần bằng phần đạt được ở phút 3.
:::

::: solution exr:sdl-lab-minute7
(a) Cốc giảm từ 63,0625 xuống \qty{58.5625}{°C}, tức \qty{4.5}{K}, trong \qty{120}{s}. Nó mất $628 \times 4{,}5/120 = \qty{23.55}{W}$, và $\Phi_\mathrm{h} = 23{,}55 - 4{,}77 = \qty{18.78}{W}$. (b) $P = 0{,}830^2/3{,}3 = \qty{0.209}{W}$, và $\eta = 0{,}209/18{,}78 = 0{,}0111$. (c) Cốc ở \qty{333.90}{K} và bát ở \qty{289.275}{K}, nên $\eta_\mathrm{C} = 1 - 289{,}275/333{,}90 = 0{,}134$. Mô-đun đạt $0{,}0111/0{,}134 = 0{,}083$ giới hạn ấy, so với 0,085 ở phút 3. Cả hai hiệu suất đều giảm khi cốc nguội, còn tỉ số của chúng hầu như không đổi.
:::

::: answer exr:sdl-lab-early
(a) \qty{1707}{J}. (b) \qty{1236}{J} và 1,38. (c) 97,2, và mô-đun đạt 0,014 giới hạn ấy.
:::

::: solution exr:sdl-lab-early
(a) Cốc giảm $21{,}0000 - 18{,}3125 = \qty{2.6875}{K}$, nên nước trong cốc mất $628 \times 2{,}6875 = \qty{1688}{J}$. Cộng thêm \qty{19}{J} từ không khí, $Q_\mathrm{c} = \qty{1707}{J}$. (b) Cường độ dòng điện là $(2{,}080 + 2{,}041)/2 = \qty{2.06}{A}$, nên $W_\mathrm{in} = 5{,}00 \times 2{,}06 \times 120 = \qty{1236}{J}$, và $Q_\mathrm{c}/W_\mathrm{in} = 1707/1236 = 1{,}38$. (c) Ở phút 2, cốc ở \qty{291.46}{K} và thấp hơn bát \qty{3.0}{K}. Giới hạn là $291{,}46/3{,}0 = 97{,}2$, và mô-đun đạt $1{,}38/97{,}2 = 0{,}014$ giới hạn ấy. Độ chênh nhỏ làm giới hạn rất lớn, nhưng hao phí của mô-đun không giảm theo. Dòng điện làm nóng mô-đun và sự dẫn nhiệt làm nhiệt rò ngược lại, nên mô-đun luôn ở xa dưới giới hạn.
:::
