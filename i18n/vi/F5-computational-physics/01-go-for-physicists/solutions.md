---
title: Lời giải
source: content/F5-computational-physics/01-go-for-physicists/solutions.md
source_hash: "266c5da3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gop-ready
1. $y = h - g t^2/2$ và $v_y = -g t$, chạm đất tại $T = \sqrt{2h/g}$.
2. $t_{n+1} = t_n + \Delta t$ và $y_{n+1} = y_n + \Delta t\,f(t_n, y_n)$.
3. Để tới một thời điểm cố định cần $T/\Delta t$ bước. Mỗi bước thêm một sai số bậc $\Delta t^2$, nên gộp lại chúng cho một sai số bậc $\Delta t$, miễn là các sai số không lớn dần từ bước này sang bước khác.
4. Nhiều nhất là $M\delta^2/2$, theo dạng Lagrange của phần dư.
:::

::: answer chk:gop-first
1. `time 1.010 s, speed 9.90 m/s`, vì $T = \qty{1.009810}{s}$ và $v = \qty{9.902853}{m/s}$.
2. `19.81` và `19.8057`.
3. Nó cho 3,5. Hằng `7.0` là một số dấu phẩy động, nên phép chia được làm theo dấu phẩy động.
:::

::: answer chk:gop-types
1. $(t, y, v) = (0, 20, 0)$, $(0{,}5; 20; -4{,}903325)$, $(1{,}0; 17{,}5483375; -9{,}80665)$ và $(1{,}5; 12{,}6450125; -14{,}709975)$, theo s, m và m/s. @eq:gop-euler-path, hay $y_3 = 20 - 9{,}80665 \times 1{,}5 \times 1{,}0/2$, cũng cho 12,6450125 m.
2. Vận tốc mới, vì `v` đã thay đổi khi dòng thứ hai chạy.
3. $3{,}0 \times 4{,}4482216 = \qty{13.344665}{N s}$, từ `j.NewtonSeconds()`.
:::

::: answer chk:gop-packages
1. `Path`, `ErrStep` và `State`, những tên bắt đầu bằng chữ hoa.
2. Dòng tiêu đề và dòng `0.0000,0.000000,0.000000`: một trạng thái, vì vòng lặp dừng ngay ở một độ cao không nằm trên mặt đất.
3. Để đơn vị đi cùng con số. Một người đọc hay một chương trình mở tệp sẽ thấy các độ cao tính bằng mét.
:::

::: answer chk:gop-tests
1. $5 \times 10^{-7}$ m/s, nửa đơn vị của chữ số thập phân cuối của `want`.
2. $T = \qty{1.009810}{s}$, nên cửa sổ đi từ $\qty{0.0050000}{s}$ tới $0{,}005 + 0{,}0001/(8 \times 1{,}009810) = \qty{0.0050124}{s}$.
3. Các tỉ số là $0{,}0800/0{,}0201 = 3{,}98$ và $0{,}0201/0{,}0050 = 4{,}02$, gần $2^2$, nên bậc là 2.
:::

::: answer chk:gop-debugging
1. Độ lớn đúng còn dấu sai, điều này chỉ về thứ tự của hai lệnh cập nhật, như ở phiên bản C. Một hằng số sai hay một thừa số bị mất sẽ làm đổi độ lớn.
2. Một trường hợp nhỏ thất bại vì một lí do, chạy trong chốc lát, và vài bước của nó kiểm tra được bằng tay. Khi nó thất bại, người đọc thấy ngay lỗi nào đã quay lại.
3. 395 ns, lần nhanh nhất, vì công việc khác trên máy chỉ có thể làm một lần chạy chậm đi. Hãy báo nó kèm máy, phiên bản Go và độ phân tán từ 395 đến 520 ns.
:::

::: answer chk:gop-history
1. 9 lần chạy, vì $2^8 = 256$ và $2^9 = 512$.
2. Một lần chạy thất bại do ngẫu nhiên sẽ đánh dấu một commit tốt là hỏng. Khi đó lần tìm đi vào nửa sai và chỉ ra sai commit.
3. Mã băm của commit, phiên bản Go, dữ liệu vào cùng tổng kiểm tra của các tệp, và hạt giống của các số ngẫu nhiên nếu có.
:::

::: answer chk:gop-lab
1. Mỗi đầu của dãy muộn nhiều nhất một chu kì, 10 ms. Vì thế khoảng có thể lệch tới 10 ms về mỗi phía.
2. Một cú chạm lúc nằm yên có thể đưa một hai số đọc xuống dưới ngưỡng trước lần thả. Một cú nảy trên đệm cũng có thể làm vậy sau đó. Chuyển động rơi là dãy dài nhất.
3. $u(T) = T\,u(h)/(2h) = 0{,}403924 \times 0{,}001/1{,}6 = \qty{0.25}{ms}$.
:::

## Chương trình, hàm và kiểu

::: answer exr:gop-predict-check
(a) Không chữ số nào cho tới khi một phép kiểm thử xác nhận chúng; một chương trình chạy được vẫn có thể sai ở mọi chữ số. (b) Muộn, khoảng nửa bước: $e = \qty{0.050096}{s}$. (c) Một dung sai suy ra từ sai số của phương pháp: cửa sổ của @eq:gop-bound, hoặc $\Delta t$ như một phép kiểm tra lỏng hơn.
:::

::: solution exr:gop-predict-check
(a) Trình biên dịch kiểm tra ngữ pháp và các kiểu, không kiểm tra vật lí. @sec:gop-first-program cho thấy một chương trình có con số đúng vì nó khớp với một phép tính tay, và @ex:gop-tolerance cho thấy ba chương trình lỗi chạy mà không than phiền gì. (b) @eq:gop-euler-path đặt độ cao của các bước lên parabol chính xác bị dời muộn đi $\Delta t/2$, nên quả bóng chạm đất muộn. @ex:gop-euler-landing tìm được 2,069716 s so với 2,019620 s. (c) Dung sai $10^{-12}$ s làm mã đúng thất bại, còn dung sai 1 s cho mã lỗi qua. Độ lớn sai số của phương pháp, từ @eq:gop-bound, cho dung sai đúng.
:::

::: answer exr:gop-drop-heights
(a) `1.0 m: time 0.452 s, speed 4.43 m/s`, rồi 1,010 s và 9,90 m/s, 2,020 s và 19,81 m/s, 3,029 s và 29,71 m/s. (b) $T \propto \sqrt{h}$: độ cao gấp bốn thì thời gian gấp đôi.
:::

::: solution exr:gop-drop-heights
(a) Đặt thân của `main` vào trong vòng lặp `for _, h := range []float64{1, 5, 20, 45} {`, khai báo `g` trước vòng lặp, và in `h` với `%.1f`. Các giá trị chính xác là $T = 0{,}451601$; 1,009810; 2,019620 và $\qty{3.029430}{s}$, và $v = 4{,}428691$; 9,902853; 19,805706 và $\qty{29.708559}{m/s}$. (b) Từ 5 m lên 20 m, thời gian gấp đôi, từ 1,010 lên 2,020 s, và từ 5 m lên 45 m nó gấp ba, tới 3,029 s. Tốc độ theo cùng định luật đó, $v = gT$.
:::

::: answer exr:gop-half
(a) $y = h$: hằng `1/2` là một phép chia số nguyên và cho 0. (b) `0.5*g*t*t` hoặc `g*t*t/2`. (c) Có: ở đó `1/2` bằng 0,5.
:::

::: solution exr:gop-half
(a) Go tính `1/2` trước khi gặp `g`. Cả hai đều là hằng nguyên, nên phép chia là phép chia số nguyên và cho 0. Khi đó tích `0*g*t*t` bằng 0.0, và dòng này biên dịch được vì một hằng 0 có thể trở thành một `float64`. (b) Viết một hằng dấu phẩy động, `0.5*g*t*t`, hoặc đặt phép chia ở cuối, `g*t*t/2`, khi vế trái đã là một `float64`. (c) Một ngôn ngữ trong đó `/` luôn cho số thập phân, như Python 3, tính ra 0,5 và đúng độ cao. Không thói quen nào an toàn qua mọi ngôn ngữ, nên một phép kiểm thử độ cao phải bắt được lỗi: với $t = T$ nó phải cho 0, còn dòng này cho $h$.
:::

::: answer exr:gop-steps-by-hand
(a) $(2{,}0; 5{,}290025; -19{,}6133)$ là trạng thái cuối cùng trên mặt đất, và độ cao tiếp theo là $\qty{-4.516625}{m}$. (b) $t_\mathrm{L} = \qty{2.269716}{s}$. (c) $e = \qty{0.250096}{s}$, nằm trong cửa sổ từ 0,25 đến 0,265473 s.
:::

::: solution exr:gop-steps-by-hand
(a) Bốn trạng thái đầu là các trạng thái của @chk:gop-types. Tiếp theo là $(2{,}0; 5{,}290025; -19{,}6133)$, và độ cao tiếp theo là $5{,}290025 - 19{,}6133 \times 0{,}5 = \qty{-4.516625}{m}$. (b) $t_\mathrm{L} = 2{,}0 + 5{,}290025/19{,}6133 = 2{,}0 + 0{,}269716 = \qty{2.269716}{s}$. (c) $e = 2{,}269716 - 2{,}019620 = \qty{0.250096}{s}$. Cửa sổ của @eq:gop-bound đi từ $\Delta t/2 = 0{,}25$ s tới $0{,}25 + 0{,}25/(8 \times 2{,}019620) = \qty{0.265473}{s}$, và sai số nằm gần đầu dưới của nó.
:::

::: answer exr:gop-euler-path
(a) $v_n = -g\,n\,\Delta t = -g t_n$. (b) Mỗi bước thêm $v_n\,\Delta t = -g t_n\,\Delta t$, điều này đưa công thức từ $n$ sang $n + 1$. (c) Mỗi bước dịch chuyển quả bóng với vận tốc ở đầu bước, vận tốc này chậm hơn tới $g\,\Delta t$ trong suốt bước.
:::

::: solution exr:gop-euler-path
(a) $v_0 = 0$ và mỗi bước trừ đi $g\,\Delta t$, nên sau $n$ bước $v_n = -g n\,\Delta t = -g t_n$. (b) Công thức đúng với $n = 0$, khi $y_0 = h$. Nếu nó đúng với $n$, thì $y_{n+1} = h - g t_n (t_n - \Delta t)/2 - g t_n\,\Delta t = h - g t_n (t_n + \Delta t)/2$. Với $t_{n+1} = t_n + \Delta t$, đây là $h - g t_{n+1} (t_{n+1} - \Delta t)/2$. Khai triển, $t_n (t_n - \Delta t) = (t_n - \Delta t/2)^2 - \Delta t^2/4$, cho @eq:gop-euler-path. (c) Trong bước bắt đầu từ $t_n$, tốc độ thật tăng từ $g t_n$ lên $g t_{n+1}$, nhưng bước này dùng $g t_n$ suốt cả bước. Quả bóng rơi thiếu $g\,\Delta t^2/2$ trong mỗi bước. Sau $n$ bước, các phần thiếu cộng lại thành $g t_n\,\Delta t/2$, khoảng cách giữa parabol và các chấm của @fig:gop-euler-steps.
:::

::: answer exr:gop-feet
(a) `type Metre float64`, `type Foot float64` và `func (f Foot) Metres() Metre { return Metre(float64(f) * 0.3048) }`. (b) Một dung sai cỡ $10^{-12}$ m; 0,3048 không có dạng nhị phân chính xác. (c) Mọi dòng cộng, trừ hay so sánh một `Metre` với một `Foot`.
:::

::: solution exr:gop-feet
(a) Hai kiểu và phương thức như trong đáp số, với một chú thích tài liệu cho mỗi cái, như trong `examples/F5/units`. (b) Phép kiểm thử tính `Foot(1000).Metres()` và so nó với 304.8. Một `float64` chỉ giữ 0,3048 và 304,8 tới khoảng 16 chữ số, nên tích có thể khác 304,8 ở chữ số cuối. Chương 2 giải thích vì sao. Dung sai $10^{-12}$ m lớn hơn thế rất nhiều và nhỏ hơn rất nhiều so với mọi lỗi thật. (c) Một dòng như `alt + 100*units.Foot(1)` với `alt` là một `Metre`, hoặc một lời gọi truyền một `Foot` vào chỗ cần một `Metre`. Trình biên dịch từ chối nó với một thông báo kiểu không khớp.
:::

## Gói và tệp

::: answer exr:gop-moon
(a) 52 trạng thái; hai trạng thái cuối là `5.0000,0.155000,-8.100000` và `5.1000,-0.655000,-8.262000`. (b) $T = \qty{4.969040}{s}$ và $t_\mathrm{L} = \qty{5.019136}{s}$. (c) $e = \qty{0.050096}{s}$, cùng nửa bước như trên Trái Đất.
:::

::: solution exr:gop-moon
(a) Cờ `-g` thay trường. Các bước tới $(5{,}0; 0{,}155; -8{,}1)$ rồi xuống dưới mặt đất, nên tệp chứa các trạng thái $n = 0$ tới 51. (b) $T = \sqrt{40/1{,}62} = \qty{4.969040}{s}$, và phép nội suy cho $5{,}0 + 0{,}155/8{,}1 = \qty{5.019136}{s}$. (c) $e = 0{,}050096$ s trên Mặt Trăng cũng như trên Trái Đất, tới sáu chữ số thập phân. @eq:gop-bound cho biết vì sao: sai số bằng nửa bước dù trường là gì, cộng nhiều nhất $\Delta t^2/(8T)$. Chuyển động rơi trên Mặt Trăng lâu hơn, nên có nhiều bước hơn, nhưng mỗi lần vẫn trễ cùng nửa bước đó.
:::

::: answer exr:gop-read-csv
(a) 1,029698 m. (b) Ở trạng thái cuối, $t = 2{,}1$ s, vì khoảng cách $g t_n\,\Delta t/2$ tăng theo thời gian.
:::

::: solution exr:gop-read-csv
(a) Mở tệp bằng `os.Open`, đọc mọi hàng bằng `csv.NewReader(f).ReadAll()`, bỏ qua hàng đầu, và đọc hai trường đầu của mỗi hàng bằng `strconv.ParseFloat`. So mỗi độ cao với $20 - 9{,}80665\,t^2/2$. Tại $t = 2{,}1$ s, độ cao chính xác là $-1{,}623663$ m còn tệp cho $-0{,}593965$ m, khoảng cách 1,029698 m. (b) @eq:gop-euler-path, hay @exr:gop-euler-path, cho khoảng cách $g t_n\,\Delta t/2 = 9{,}80665 \times 2{,}1 \times 0{,}1/2 = \qty{1.029698}{m}$ ở trạng thái cuối. Khoảng cách tăng tỉ lệ với thời gian, nên trạng thái cuối có khoảng cách lớn nhất.
:::

## Kiểm thử

::: answer exr:gop-window
(a) Từ 0,0050000 đến $\qty{0.0050037}{s}$. (b) Nó qua được dung sai $\Delta t$ và không qua được cửa sổ. (c) `if e := got - want; e < dt/2 || e > dt/2+dt*dt/(8*want) {` rồi tới `t.Errorf`.
:::

::: solution exr:gop-window
(a) $T = \sqrt{112/9{,}80665} = \qty{3.379471}{s}$, nên cửa sổ đi từ $\Delta t/2 = \qty{0.005}{s}$ tới $0{,}005 + 0{,}0001/(8 \times 3{,}379471) = \qty{0.0050037}{s}$. (b) $0{,}0049 < 0{,}01$, nên nó qua được dung sai $\Delta t$. Nó nằm dưới $\Delta t/2$, ngoài cửa sổ, nên cửa sổ bắt được nó. (c) Trong một hàm kiểm thử, với `got := Land(56, gn, dt)` và `want := FallTime(56, gn)`, dòng của đáp số kiểm tra cả hai đầu của @eq:gop-bound. Thông báo của nó nên in ra `e` và hai đầu.
:::

::: answer exr:gop-version-c
(a) Mỗi bước thêm $v_{n+1}\,\Delta t = -g t_{n+1}\,\Delta t$. (b) Độ cao của nó nằm trên parabol chính xác bị dời sớm đi $\Delta t/2$. (c) Sai số của nó là $-\Delta t/2$, giảm một nửa khi bước giảm một nửa; nó không qua được `TestBound`.
:::

::: solution exr:gop-version-c
(a) Vận tốc vẫn là $v_n = -g t_n$. Bây giờ $y_{n+1} = y_n - g t_{n+1}\,\Delta t$, nên $y_n = h - g\,\Delta t^2 (1 + 2 + \dots + n) = h - g t_n (t_n + \Delta t)/2$. (b) Biến đổi thành bình phương đủ, $y_n = h + g\,\Delta t^2/8 - (g/2)(t_n + \Delta t/2)^2$. Đó là parabol chính xác bị dời sớm đi $\Delta t/2$ và nâng lên $g\,\Delta t^2/8$, nên quả bóng chạm đất sớm khoảng nửa bước; @ex:gop-tolerance tìm được $e = \qty{-0.005000}{s}$ với $\Delta t = 0{,}01$ s. (c) Một sai số $-\Delta t/2$ giảm một nửa khi bước giảm một nửa, nên các tỉ số của `TestOrder` gần 2. `TestBound` đòi $e \ge \Delta t/2$, và phiên bản C không qua được nó.
:::

::: answer exr:gop-self-convergence
(a) Tới bậc đầu, cả hai hiệu đều là $C\,\Delta t^p (1 - 2^{-p})$ nhân với $1$ và $2^{-p}$. (b) Các số hạng $C\,\Delta t$ triệt tiêu nhau. (c) Tỉ số là 1,986; ước lượng là 2,0195380 s, thấp hơn $T$ một lượng $\qty{8.2e-5}{s}$.
:::

::: solution exr:gop-self-convergence
(a) $x(\Delta t) - x(\Delta t/2) = C\,\Delta t^p (1 - 2^{-p}) + O(\Delta t^{p+1})$, và chia đôi mọi bước cho $x(\Delta t/2) - x(\Delta t/4) = C\,\Delta t^p\,2^{-p}(1 - 2^{-p}) + O(\Delta t^{p+1})$. Tỉ số tiến tới $2^p$, và $x_0$ đã bị khử. (b) $2x(\Delta t/2) - x(\Delta t) = 2x_0 + C\,\Delta t - x_0 - C\,\Delta t + O(\Delta t^2) = x_0 + O(\Delta t^2)$. Đây là phép ngoại suy Richardson. (c) $(2{,}0697162 - 2{,}0447162)/(2{,}0447162 - 2{,}0321271) = 0{,}0250000/0{,}0125891 = 1{,}986$, nên $p = 1$. Ước lượng $2 \times 2{,}0321271 - 2{,}0447162 = \qty{2.0195380}{s}$ thấp hơn $T = \qty{2.0196200}{s}$ một lượng $\qty{8.2e-5}{s}$. Riêng lần chạy ở 0,025 s đã lệch 0,0125 s, lớn hơn khoảng 150 lần.
:::

::: hint exr:gop-self-convergence
Viết $x(\Delta t)$, $x(\Delta t/2)$ và $x(\Delta t/4)$ chỉ với số hạng đầu, rồi trừ cho nhau.
:::

::: answer exr:gop-chord
(a) $P - \ell$ có đạo hàm bậc hai bằng $-g$ và bằng không ở cả hai đầu của bước. (b) Nhiều nhất là $g\,\Delta t^2/8$, ở giữa bước. (c) $T = \qty{0.403924}{s}$ và $e = \qty{0.677653}{s}$, nằm trong cửa sổ từ 0,5 đến 0,809464 s.
:::

::: solution exr:gop-chord
(a) $\ell$ là một đường thẳng, nên $(P - \ell)'' = -g$. Một đa thức bậc hai có đạo hàm bậc hai bằng $-g$ và bằng không tại $t_n$ và $t_n + \Delta t$ là $(g/2)(t - t_n)(t_n + \Delta t - t)$. (b) Tích $(t - t_n)(t_n + \Delta t - t)$ của hai số có tổng $\Delta t$ lớn nhất khi chúng bằng nhau, ở giữa bước. Khi đó nó bằng $\Delta t^2/4$, nên khoảng cách là $g\,\Delta t^2/8$. (c) $T = \sqrt{1{,}6/9{,}80665} = \qty{0.403924}{s}$. Bước đầu tiên để quả bóng ở 0,8 m, vì nó bắt đầu từ trạng thái nghỉ. Bước thứ hai sẽ đưa nó tới $0{,}8 - 9{,}80665 = \qty{-9.00665}{m}$, nên $t_\mathrm{L} = 1 + 0{,}8/9{,}80665 = \qty{1.081577}{s}$ và $e = \qty{0.677653}{s}$. Cửa sổ đi từ 0,5 s tới $0{,}5 + 1/(8 \times 0{,}403924) = \qty{0.809464}{s}$. Bất đẳng thức vẫn đúng cả với một bước dài hơn toàn bộ chuyển động rơi.
:::

::: hint exr:gop-chord
Hiệu $P - \ell$ là một đa thức bậc hai theo $t$, bằng không ở cả hai đầu của bước. Viết nó thành tích của hai thừa số.
:::

## Lỗi, lịch sử và bài thực hành

::: answer exr:gop-bisect-count
(a) 5, 10 và 20 lần chạy. (b) 30 phút so với tới 2997 phút, khoảng 50 giờ.
:::

::: solution exr:gop-bisect-count
(a) Số lần chạy là $k$ nhỏ nhất có $2^k \ge N$. Với $N = 20$, $2^5 = 32$ và $2^4 = 16$, nên cần 5 lần chạy. Với $N = 1000$, $2^{10} = 1024$, nên cần 10 lần chạy. Với $N = 10^6$, $2^{20} = 1\,048\,576$, nên cần 20 lần chạy. (b) Phép chia đôi mất $10 \times 3 = 30$ phút. Thử từng commit một cần tới 999 lần chạy, vì commit cuối đã biết là thất bại, và $999 \times 3 = 2997$ phút, khoảng 50 giờ.
:::

::: answer exr:gop-version-a
(a) Nó trả về 0,6 s so với $T = \qty{0.403924}{s}$. (b) Sai số 0,196076 s của nó qua được dung sai 0,2 s và không qua được cửa sổ từ 0,1 đến 0,112379 s. (c) Kiểm thử cửa sổ với trường hợp này; các tỉ số của `TestOrder` nhảy lung tung và thất bại do tình cờ, không phải do thiết kế.
:::

::: solution exr:gop-version-a
(a) Các trạng thái là $(0; 0{,}8; 0)$, rồi $(0{,}2; 0{,}8; -1{,}96133)$, rồi $(0{,}4; 0{,}407734; -3{,}92266)$, rồi $(0{,}6; -0{,}376798; -5{,}88399)$, theo s, m và m/s. Trạng thái đầu tiên nằm tại hoặc dưới mặt đất ở 0,6 s. (b) $T = \sqrt{1{,}6/9{,}80665} = \qty{0.403924}{s}$, nên $e = \qty{0.196076}{s}$. Giá trị đó nhỏ hơn $\Delta t = \qty{0.2}{s}$, nên dung sai qua được. Cửa sổ của @eq:gop-bound đi từ 0,1 s tới $0{,}1 + 0{,}04/(8 \times 0{,}403924) = \qty{0.112379}{s}$, nên cửa sổ không qua được. (c) Chép `TestLateLanding` và cho nó cả hai đầu của cửa sổ: với `T := FallTime(h, gn)`, báo thất bại khi `e < dt/2 || e > dt/2+dt*dt/(8*T)`, với $h = 0{,}8$ m và $\Delta t = 0{,}2$ s. Gọi tên lỗi trong lời chú thích của nó. Sai số của phiên bản A phụ thuộc vào chỗ mặt đất rơi vào trong bước cuối, nên các tỉ số của `TestOrder` nhảy giữa 1,000 và 3,323. Nó thất bại ở `TestOrder` chỉ vì tình cờ có một tỉ số rời khỏi dải quanh 2. Một phép kiểm thử hồi quy nên thất bại vì đúng lí do mà nó gọi tên.
:::

::: answer exr:gop-drop-air
(a) Lực cản thêm gia tốc $k g^2 t^2$, nên vận tốc tăng thêm $k g^2 t^3/3$ và độ cao tăng thêm $k g^2 t^4/12$. (b) Chia độ cao đó tại $T$ cho tốc độ $gT$. (c) $v_\mathrm{t} = \qty{16.1}{m/s}$ và độ trễ là 2,04 ms; tốc độ khi chạm đệm, 3,96 m/s, nhỏ so với $v_\mathrm{t}$.
:::

::: solution exr:gop-drop-air
(a) Với $\dot{y} = -gt$, số hạng lực cản là $k g^2 t^2$, hướng lên. Lấy tích phân hai lần từ trạng thái nghỉ, độ thay đổi vận tốc là $k g^2 t^3/3$ và độ thay đổi độ cao là $k g^2 t^4/12$. (b) Tại thời điểm $T$ của chuyển động rơi tự do, điện thoại vẫn còn cao hơn đệm $k g^2 T^4/12$. Nó chuyển động với tốc độ $gT$, nên cần thêm $\delta T = k g T^3/12 = g^2 T^3/(12 v_\mathrm{t}^2)$. (c) Ở tốc độ giới hạn, lực cản $\tfrac12 \rho C_\mathrm{d} A v_\mathrm{t}^2$ bằng $mg$, nên $v_\mathrm{t} = \sqrt{2mg/(\rho C_\mathrm{d} A)} = \sqrt{2 \times 0{,}2 \times 9{,}80665/(1{,}2 \times 1{,}2 \times 0{,}0105)} = \qty{16.107}{m/s}$. Với $T = \qty{0.403924}{s}$, $\delta T = 9{,}80665^2 \times 0{,}403924^3/(12 \times 16{,}107^2) = \qty{2.04}{ms}$. Bước (a) cần lực cản nhỏ so với trọng lượng, tức là $\lvert \dot{y} \rvert \ll v_\mathrm{t}$. Điện thoại đạt $\sqrt{2gh} = \qty{3.96}{m/s}$, khi đó lực cản bằng $(3{,}96/16{,}107)^2 = 0{,}06$ trọng lượng, nên ước lượng đúng tới vài phần trăm.
:::

::: hint exr:gop-drop-air
Số hạng lực cản nhỏ, nên trong nó bạn có thể dùng vận tốc của chuyển động rơi tự do. Lấy tích phân gia tốc thêm vào hai lần, rồi hỏi điện thoại cần bao lâu để đi hết độ cao thêm đó.
:::
