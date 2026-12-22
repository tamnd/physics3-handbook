---
title: Bài tập
source: content/B1-physics-of-everyday-things/02-running-and-jumping/exercises.md
source_hash: "4fbf9908"
translator: agent
reviewed_by: ""
---

Hãy cho mỗi đáp án với số chữ số có nghĩa của dữ liệu. Lấy $\const{g}$ làm gia tốc rơi tự do trừ khi bài cho các giá trị khác, và bỏ qua không khí trừ khi bài nói khác. Một giá trị được ghi là giá trị mô hình là một số tròn cho một mô hình, không phải một phép đo.

## Bật nhảy tại chỗ

::: exercise exr:jmp-hang-time (Lơ lửng trên không) {level=1 kind=computation}
Một cầu thủ bóng rổ nhảy lên, và khối tâm nâng lên $\qty{0.90}{m}$ từ lúc rời đất tới đỉnh. Cầu thủ tiếp đất ở tư thế của lúc rời đất. (a) Tìm tốc độ rời đất và thời gian bay. (b) Tìm thời gian $t_\mathrm{top}$ mà khối tâm ở trong $\qty{0.30}{m}$ trên cùng của độ nâng, như trong @fig:jmp-exr-hang. Đó là bao nhiêu phần của pha bay? (c) Tìm tốc độ của khối tâm ở độ cao $\qty{0.60}{m}$ trên điểm rời đất. Vì sao cầu thủ có vẻ lơ lửng trên không?
:::

::: figure fig:jmp-exr-hang {fig=b1-02-exr-hang width=0.65}
Độ cao $y$ của khối tâm theo thời gian trong một lần nhảy nâng lên $\qty{0.90}{m}$. Dải tô màu là $\qty{0.30}{m}$ trên cùng của độ nâng, và mũi tên đánh dấu thời gian $t_\mathrm{top}$ mà khối tâm ở trong dải đó.
:::

::: exercise exr:jmp-trapezoid (Một bản ghi bàn đo lực gồm ba phần) {level=2 kind=computation}
Một người $\qty{60}{kg}$ bật nhảy từ tư thế khuỵu gối, từ trạng thái đứng yên. @fig:jmp-exr-trapezoid là một mô hình của bản ghi bàn đo lực. $F_\mathrm{N}$ tăng theo một đường thẳng từ trọng lượng ở $t = 0$ tới $\qty{1400}{N}$ ở $\qty{0.10}{s}$. Nó giữ ở $\qty{1400}{N}$ tới $\qty{0.25}{s}$, rồi giảm theo một đường thẳng về không lúc rời đất, ở $\qty{0.32}{s}$. (a) Tìm xung lượng của $F_\mathrm{N}$ và xung lượng của hợp lực trong pha đẩy. (b) Tìm tốc độ rời đất và độ cao của lần nhảy. (c) Tốc độ đi lên lớn nhất ở thời điểm nào, và bằng bao nhiêu? (d) Tìm lực trung bình theo thời gian, tính theo số lần trọng lượng. Diện tích dưới đường tốc độ cho quãng đường đẩy $d = \qty{0.480}{m}$. Tìm lực trung bình theo quãng đường bằng @eq:jmp-push-height, và so sánh hai giá trị trung bình.
:::

::: figure fig:jmp-exr-trapezoid {fig=b1-02-exr-trapezoid width=0.7}
Lực của mặt đất $F_\mathrm{N}$ trong một lần bật nhảy từ tư thế khuỵu gối của một người $\qty{60}{kg}$ theo thời gian, một bản ghi mô hình. Lực tăng từ trọng lượng, giữ không đổi rồi giảm về không lúc rời đất. Đường nằm ngang là trọng lượng $mg$.
:::

::: exercise exr:jmp-force-means (Hai giá trị trung bình của một lực giảm dần) {level=3 kind=derivation}
Trong một lần bật nhảy từ tư thế khuỵu gối, từ trạng thái đứng yên ở $t = 0$, cho lực của mặt đất giảm theo một đường thẳng, $F_\mathrm{N} = mg\,(3 - 2t/t_\mathrm{p})$, tới lúc rời đất ở $t_\mathrm{p}$. Mô hình bỏ qua đoạn giảm ngắn cuối cùng của lực từ $mg$ về không. (a) Tìm $v(t)$, tốc độ rời đất $v_0$, quãng đường đẩy $d$ và độ cao $h$, theo $g$ và $t_\mathrm{p}$. (b) Chứng tỏ rằng lực trung bình theo thời gian là $2\,mg$ và lực trung bình theo quãng đường là $1{,}75\,mg$, với mọi $t_\mathrm{p}$. (c) Chứng tỏ rằng với mọi pha đẩy, lực trung bình theo quãng đường là $\int F_\mathrm{N} v\,\mathrm{d}t \big/ \int v\,\mathrm{d}t$. Giải thích vì sao một lực giảm trong khi tốc độ tăng có trung bình theo quãng đường nhỏ hơn trung bình theo thời gian.
:::

## Công suất của một lần nhảy

::: exercise exr:jmp-two-stage (Một pha đẩy gồm hai giai đoạn) {level=2 kind=computation}
Một người $\qty{70}{kg}$ bật nhảy từ tư thế khuỵu gối, từ trạng thái đứng yên. Trong một mô hình của pha đẩy, lực của mặt đất là $2{,}6\,mg$ trong $\qty{0.12}{s}$ rồi $1{,}6\,mg$ trong $\qty{0.16}{s}$, tới lúc rời đất. @fig:jmp-exr-two-stage cho thấy lực và công suất. (a) Tìm tốc độ ở bước nhảy của lực và lúc rời đất. (b) Tìm quãng đường đẩy, độ cao của lần nhảy, năng lượng của pha đẩy và công suất trung bình. (c) Tìm công suất ở thời điểm ngay trước bước nhảy của lực, ở thời điểm ngay sau nó và lúc rời đất. (d) Tìm tỉ số của công suất đỉnh và công suất trung bình. So sánh nó với một pha đẩy có lực không đổi và với bản ghi mô hình của @sec:jmp-power.
:::

::: figure fig:jmp-exr-two-stage {fig=b1-02-exr-two-stage width=0.75}
Một lần bật nhảy từ tư thế khuỵu gối với một pha đẩy gồm hai giai đoạn, một mô hình. Trên: lực của mặt đất trên trọng lượng theo thời gian. Dưới: công suất $P = F_\mathrm{N} v$ tính bằng kilôoát, với công suất trung bình của pha đẩy (nét đứt).
:::

::: exercise exr:jmp-power-limit (Khi công suất là giới hạn) {level=2 kind=computation}
Lấy các giá trị mô hình: cơ nhảy cho nhiều nhất $\qty{300}{W}$ trên mỗi kilôgam, và cơ nhảy chiếm tỉ lệ $\phi = 0{,}20$ của cơ thể. Một người bật nhảy từ tư thế khuỵu gối với một lực không đổi trên quãng đường đẩy $d$. (a) Chứng tỏ rằng công suất đỉnh trên mỗi kilôgam cơ thể đạt được lúc rời đất và bằng $g(1 + h/d)\sqrt{2gh}$. (b) Với $d = \qty{0.45}{m}$, tìm độ cao mà ở đó công suất đỉnh chạm tới giới hạn (@fig:jmp-exr-power-limit). Tìm lực trên trọng lượng và thời gian đẩy. (c) Tìm độ cao với $d = \qty{0.30}{m}$ và $d = \qty{0.60}{m}$. Khuỵu sâu hơn có giúp ích không khi công suất là giới hạn? (d) Chứng tỏ rằng công suất trung bình trên mỗi kilôgam bằng một nửa công suất đỉnh, với mọi $d$.
:::

::: figure fig:jmp-exr-power-limit {fig=b1-02-exr-power-limit width=0.75}
Công suất đỉnh trên mỗi kilôgam cơ thể của một pha đẩy có lực không đổi theo độ cao của lần nhảy, với hai quãng đường đẩy. Đường nằm ngang nét đứt là giới hạn của bài, và các chấm đánh dấu chỗ mỗi đường cong gặp nó.
:::

## Chạy nhanh

::: exercise exr:jmp-jogger-step (Một người chạy bộ trong một đoạn video) {level=1 kind=computation}
Một người chạy bộ chạy với $\qty{4.0}{m/s}$ và thực hiện 2,9 bước mỗi giây. Một đoạn video cho thời gian tiếp xúc $\qty{0.24}{s}$. (a) Tìm độ dài bước và thời gian của một bước. (b) Tìm thời gian trên không, lực thẳng đứng trung bình trong pha tiếp xúc trên trọng lượng, và lực đỉnh trên trọng lượng của một nửa hình sin theo @eq:jmp-fmax. (c) Tìm thời gian vung từ @eq:jmp-swing và độ dài tiếp xúc. Kiểm tra rằng @eq:jmp-step-length cho độ dài bước của (a).
:::

::: exercise exr:jmp-swing-shorter (Một cú vung chân nhanh hơn) {level=2 kind=computation}
Trong @mod:jmp-runner lấy $L_\mathrm{c} = \qty{1.0}{m}$ và lực trung bình trong pha tiếp xúc $\bar F_\mathrm{c}/W = 2{,}3$. (a) Tìm tốc độ cao nhất với $t_\mathrm{sw} = \qty{0.34}{s}$, cùng với thời gian tiếp xúc, thời gian trên không và tần số bước. (b) Một người chạy có cùng lực và cùng độ dài tiếp xúc vung chân trong $\qty{0.32}{s}$. Tìm tốc độ cao nhất và phần tăng tính theo phần trăm. (c) Lực trên trọng lượng bằng bao nhiêu thì cho cùng phần tăng đó với $t_\mathrm{sw} = \qty{0.34}{s}$? (d) Chứng tỏ rằng độ dài bước như nhau trong (a) và (b). @fig:jmp-exr-swing cho thấy tốc độ cao nhất theo lực với hai thời gian vung.
:::

::: figure fig:jmp-exr-swing {fig=b1-02-exr-swing width=0.7}
Tốc độ cao nhất của @eq:jmp-top-speed theo lực trung bình trong pha tiếp xúc trên trọng lượng, với $L_\mathrm{c} = \qty{1.0}{m}$, cho hai thời gian vung. Các chấm đánh dấu $\bar F_\mathrm{c}/W = 2{,}3$.
:::

::: exercise exr:jmp-speed-limit (Một giới hạn của tốc độ tăng lực) {level=3 kind=derivation}
Weyand và các cộng sự thấy rằng thời gian để tạo ra lực, không phải bản thân lực, giới hạn tốc độ. Làm một mô hình, cho lực trung bình trên trọng lượng trong pha tiếp xúc tăng theo thời gian tiếp xúc, $\bar F_\mathrm{c}/W = r\,t_\mathrm{c}$, với một tốc độ tăng cố định $r$. (a) Với $L_\mathrm{c} = v t_\mathrm{c}$, chứng tỏ rằng @eq:jmp-top-speed trở thành $t_\mathrm{sw} v^2 + L_\mathrm{c} v - 2rL_\mathrm{c}^2 = 0$. (b) Lấy $r$ từ các vận động viên chạy nước rút ở tốc độ cao nhất, 2,08 lần trọng lượng trong $\qty{0.108}{s}$, với $L_\mathrm{c} = \qty{1.0}{m}$ và $t_\mathrm{sw} = \qty{0.34}{s}$. Tìm tốc độ cao nhất. (c) Tìm tốc độ cao nhất với một tốc độ tăng lực lớn hơn 10 phần trăm. Tốc độ cao nhất $\qty{12.35}{m/s}$ cần tốc độ tăng lực bằng bao nhiêu? (d) Tìm tốc độ cao nhất với $L_\mathrm{c} = \qty{1.2}{m}$ ở tốc độ tăng lực của (b).
:::

## Chân như những lò xo

::: exercise exr:jmp-pogo (Một chiếc gậy nhảy lò xo) {level=1 kind=computation}
Một em bé trên một chiếc gậy nhảy lò xo có khối lượng $\qty{45}{kg}$ tính cả gậy. Coi lò xo của gậy, $k = \qty{8.0}{kN/m}$, là chân không khối lượng của @mod:jmp-spring-mass. Em bé chạm đất với $v_\mathrm{l} = \qty{2.0}{m/s}$. (a) Tìm $\omega$ và nửa chu kì. (b) Tìm độ lún $s_\mathrm{e}$, biên độ $A$ và lực đỉnh, cả tính theo số lần trọng lượng. (c) Tìm thời gian tiếp xúc chính xác. (d) Tìm thời gian bay và số lần nảy mỗi giây. (e) Tìm độ nén lớn nhất của lò xo và độ nâng của khối tâm trong pha bay.
:::

::: exercise exr:jmp-faster-run (Người chạy tăng tốc) {level=2 kind=computation}
Người chạy của @ex:jmp-run-stiffness, $\qty{70}{kg}$ với $L_0 = \qty{0.90}{m}$, bây giờ chạy với $\qty{7.0}{m/s}$. Một đoạn video cho $t_\mathrm{c} = \qty{0.16}{s}$ và $t_\mathrm{a} = \qty{0.14}{s}$. (a) Tìm $F_\mathrm{max}$, $\Delta y$ và $k_\mathrm{vert}$. (b) Tìm $\Delta L$ và $k_\mathrm{leg}$. (c) Tìm góc $\theta_0$ của chân lúc chạm đất, ở tốc độ này và ở $\qty{5.0}{m/s}$ (@fig:jmp-exr-leg-angle). (d) Độ cứng nào thay đổi theo tốc độ, và độ cứng nào gần như giữ nguyên? So sánh với @fig:jmp-stiffness-speed.
:::

::: figure fig:jmp-exr-leg-angle {fig=b1-02-exr-leg-angle width=0.6}
Một pha tiếp xúc của người chạy, vẽ theo tỉ lệ, nhìn từ bên cạnh. Chân được vẽ lúc chạm đất, ở giữa pha tiếp xúc và lúc rời đất. Cung nét đứt có bán kính bằng chiều dài tự nhiên $L_0$, và $\theta_0$ là góc của chân so với phương thẳng đứng lúc chạm đất. Các đường kích thước đánh dấu độ co ngắn $\Delta L$ và độ dài tiếp xúc $v t_\mathrm{c}$.
:::

::: exercise exr:jmp-contact-approx (Thời gian tiếp xúc khi đẩy mạnh) {level=3 kind=derivation}
Gọi $n = F_\mathrm{max}/(mg)$ với một lần nhảy lò cò trên một chân lò xo. (a) Từ @eq:jmp-contact-exact, chứng tỏ rằng $t_\mathrm{c}/(\pi\sqrt{m/k}) = 1 + (2/\pi)\arcsin\bigl(1/(n - 1)\bigr)$. (b) Với $n$ lớn, chứng tỏ rằng hệ số này xấp xỉ $1 + 2/\bigl(\pi(n - 1)\bigr)$. Tìm sai số của dạng này ở $n = 2{,}5$; 3; 5 và 10 (@fig:jmp-exr-contact-factor). (c) Một bàn đo lực cho thấy một người $\qty{70}{kg}$ nhảy lò cò tại chỗ với $t_\mathrm{c} = \qty{0.25}{s}$ và lực đỉnh $3{,}0\,mg$. Tìm $k$ từ công thức chính xác và từ nửa chu kì của @eq:jmp-half-period. Giá trị nào đúng, và vì sao?
:::

::: figure fig:jmp-exr-contact-factor {fig=b1-02-exr-contact-factor width=0.7}
Thời gian tiếp xúc của một lần nhảy lò cò trên một chân lò xo chia cho nửa chu kì, theo $n = F_\mathrm{max}/(mg)$. Đường liền là hệ số chính xác và đường nét đứt là dạng bậc một của bài.
:::

## Kích thước và cú nhảy

::: exercise exr:jmp-cat (Một con mèo nhảy lên bàn) {level=1 kind=computation}
Một con mèo $\qty{4.0}{kg}$ nhảy từ tư thế thu mình. Khối tâm của nó nâng lên $h = \qty{1.0}{m}$ sau một pha đẩy $d = \qty{0.25}{m}$; cả hai là giá trị mô hình. (a) Tìm $w\phi$ từ @eq:jmp-height-size. Với $w = \qty{50}{J/kg}$, con mèo cần tỉ lệ cơ nhảy bằng bao nhiêu? (b) Tìm tốc độ rời đất và thời gian đẩy với một lực không đổi. (c) Tìm công suất trung bình trên mỗi kilôgam cơ thể theo @eq:jmp-push-power, rồi cộng thêm phần nâng cơ thể trong pha đẩy. Tìm tổng trên mỗi kilôgam cơ. (d) Tìm lực trên trọng lượng trong pha đẩy.
:::

::: exercise exr:jmp-beamon-altitude (Không khí loãng của Thành phố Mexico) {level=2 kind=context}
Bob Beamon nhảy được $\qty{8.90}{m}$ ở Thành phố Mexico năm 1968 (@sec:jmp-scaling). Thành phố nằm ở độ cao $\qty{2240}{m}$ [@olympedia1968marathon], ở vĩ độ khoảng $19^\circ$ bắc. Ở đó công thức trọng trường chuẩn của @moritz2000, trừ đi $\qty{3.086e-6}{m/s^2}$ cho mỗi mét độ cao, cho $g = \qty{9.779}{m/s^2}$. Khí quyển chuẩn cho không khí ở đó khối lượng riêng $\rho = \qty{0.982}{kg/m^3}$, so với $\qty{1.225}{kg/m^3}$ ở mực nước biển [@ussa1976]. Ở mực nước biển lấy $\const{g}$. (a) Với cùng tốc độ và góc rời đất, tầm xa của pha bay tỉ lệ với $1/g$. $g$ nhỏ hơn đã thêm bao nhiêu? (b) Lấy giá trị mô hình: không khí lấy đi 2 phần trăm tầm xa ở mực nước biển, tỉ lệ với khối lượng riêng. Không khí loãng hơn đã thêm bao nhiêu? (c) Ở mực nước biển, cú nhảy sẽ dài bao nhiêu? Hai hiệu ứng giải thích được phần nào của phần vượt $\qty{0.55}{m}$ so với kỉ lục cũ? Mô hình này bỏ qua những gì?
:::

::: exercise exr:jmp-arch-trunk (Một thân nặng trong kiểu nhảy Fosbury) {level=3 kind=derivation}
@eq:jmp-arc-gap trải đều khối lượng dọc theo cung. Trong một cơ thể thật, phần lớn khối lượng ở thân, ở đỉnh của cung. Lấy $\ell = \qty{1.8}{m}$ và $\alpha = \qty{1.0}{rad}$, như trong @ex:jmp-fosbury. Đặt 2/3 khối lượng trải đều trên nửa giữa của cung và 1/3 trải đều trên hai phần tư ngoài. (a) Tìm khối tâm của mỗi phần nằm dưới tâm đường tròn bao xa, tính theo phần của $R = \ell/(2\alpha)$. (b) Tìm $\delta$, và so sánh nó với cung đồng chất (@fig:jmp-exr-arch). (c) Tìm $\delta$ khi nửa giữa chứa 3/4 khối lượng và khi nó chứa toàn bộ khối lượng. Điều này có ý nghĩa gì với nhận định rằng khối tâm đi qua phía dưới xà?
:::

::: figure fig:jmp-exr-arch {fig=b1-02-exr-arch width=0.65}
Một cơ thể uốn qua xà thành một cung tròn, với nửa giữa dày là thân. Các chấm đánh dấu khối tâm của cung đồng chất và của cung có thân nặng. Các đường kích thước cho các khoảng cách $\delta_\mathrm{uniform}$ và $\delta_\mathrm{trunk}$ dưới đỉnh của cung.
:::

## Bài thực hành

::: exercise exr:jmp-lab-tilt (Một chiếc điện thoại bị nghiêng) {level=1 kind=data}
Trong @lab:jmp-phone-jump, giả sử điện thoại nằm trong túi nghiêng một góc $\theta$ so với phương thẳng đứng, và cú nhảy đi thẳng lên. Khi đó trục $y$ đọc $(F_\mathrm{N}/m)\cos\theta$. (a) Chứng tỏ rằng số đọc lúc đứng yên $R_0$, tổng của @eq:jmp-lab-speed và $v_0$ đều nhân với $\cos\theta$, và độ cao từ $v_0$ nhân với $\cos^2\theta$. (b) Kết quả mẫu từ $v_0$ là $\qty{37.7}{cm}$. Một độ nghiêng $\qty{10}{°}$ sẽ cho bao nhiêu, và một độ nghiêng $\qty{20}{°}$? (c) Độ nghiêng nào giải thích được toàn bộ hiệu số so với $\qty{39.9}{cm}$ của thời gian bay? (d) Độ nghiêng có làm thay đổi thời gian bay không? Số đọc nào của điện thoại sẽ cho thấy độ nghiêng?
:::

::: exercise exr:jmp-lab-landing (Một cú tiếp đất thấp) {level=2 kind=data}
Trong bản ghi mẫu của @lab:jmp-phone-jump, khối tâm tiếp đất thấp hơn lúc rời đất. Lấy độ cao trung bình từ $v_0$ trong bảng, $\qty{37.74}{cm}$, làm độ cao thật. (a) Tìm $v_0$ và thời gian bay với một cú tiếp đất ở độ cao của lúc rời đất. (b) Tìm thời gian bay và độ cao từ @eq:jmp-height-flight khi cú tiếp đất thấp hơn một đoạn $D = 1$, 2, 3, 4 và $\qty{5}{cm}$. Tìm sai số $\Delta h$ của mỗi trường hợp, và chứng tỏ rằng $\Delta h \approx D/2$ với $D$ nhỏ (@fig:jmp-exr-landing). (c) Độ hạ nào giải thích được toàn bộ hiệu số trung bình $\qty{2.14}{cm}$ trong bảng? (d) Việc đếm các số đọc cộng thêm $\qty{6}{ms}$ vào pha bay. Nó cho sai số bao nhiêu ở thời gian bay của (a)? Hai nguyên nhân có giải thích được hiệu số không?
:::

::: figure fig:jmp-exr-landing {fig=b1-02-exr-landing width=0.75}
Sai số $\Delta h$ của độ cao từ thời gian bay theo độ hạ $D$ lúc tiếp đất, ở tốc độ rời đất trung bình của bản ghi mẫu (liền nét), và đường $D/2$ (nét đứt). Dải là hiệu số trung bình của hai độ cao trong bản ghi mẫu, với độ bất định chuẩn của nó.
:::

::: exercise exr:jmp-lab-pairs (Vì sao ghép cặp các độ cao?) {level=3 kind=data}
Dùng năm cặp độ cao trong bảng của @lab:jmp-phone-jump. (a) Tìm độ bất định chuẩn của hiệu hai giá trị trung bình nếu bạn coi hai cách là không ghép cặp, $u = \sqrt{u_1^2 + u_2^2}$. So sánh nó với độ bất định ghép cặp của năm hiệu số. Trong mỗi trường hợp, hiệu số bằng bao nhiêu lần độ bất định? (b) Tìm hệ số tương quan của hai độ cao qua năm cú nhảy. Vì sao ghép cặp có ích? (c) Mỗi cách cần bao nhiêu cú nhảy để cho thấy hiệu số ở mức ba độ bất định chuẩn? Mỗi cách cần bao nhiêu cú nhảy để có $u = \qty{0.1}{cm}$?
:::
