---
title: Khối vật trên mặt dốc
source: content/S14-motion-and-newtons-laws/10-friction-and-slopes/03-frc-on-a-slope.md
source_hash: "b680150d"
translator: agent
reviewed_by: ""
---

Mục này kết hợp hai công cụ của chương: mô hình lực ma sát ở @sec:frc-friction và các thành phần của trọng lượng ở @sec:frc-slope-parts. Với chúng, ta tìm các lực tác dụng lên vật nằm yên trên mặt dốc, và độ nghiêng làm vật bắt đầu trượt. Sau đó ta tìm chuyển động của vật khi nó trượt, theo phương pháp năm bước ở @sec:snd-method, với trục dọc theo mặt dốc.

## Quyển sách nằm yên trên tấm ván

Hãy xét lại quyển sách của @ex:frc-book-parts, nằm yên trên tấm ván, và tìm các vật tác dụng lực lên nó. Trái Đất kéo nó xuống bằng trọng lượng. Tấm ván đẩy nó theo hai cách: phản lực pháp tuyến, vuông góc với tấm ván, và lực ma sát, dọc theo tấm ván. Lực ma sát hướng theo chiều nào? Không có lực ma sát, quyển sách sẽ trượt xuống dọc tấm ván. Lực ma sát nghỉ chống lại sự trượt này, nên nó hướng lên dốc, @fig:frc-rest-fbd.

::: figure fig:frc-rest-fbd {fig=s14-10-rest-fbd width=1}
Quyển sách của @ex:frc-book-rest nằm yên trên tấm ván. (a) Ba lực tác dụng lên quyển sách, mỗi lực mang tên vật tác dụng nó, tất cả theo cùng một tỉ lệ. (b) Giản đồ lực, theo tỉ lệ lớn hơn, với trọng lượng được tách thành hai thành phần. Hãy nhìn phản lực pháp tuyến bằng thành phần vuông góc với mặt dốc, còn lực ma sát bằng thành phần dọc theo mặt dốc.
:::

Trọng lượng không dọc theo mặt dốc, cũng không vuông góc với mặt dốc, nên ta thay nó bằng hai thành phần. Giờ mỗi lực đều dọc theo hoặc vuông góc với mặt dốc. Quyển sách không chuyển động, nên các lực dọc theo mặt dốc cân bằng nhau, và các lực vuông góc với mặt dốc cũng vậy. Theo phương vuông góc, phản lực pháp tuyến cân bằng với thành phần của trọng lượng vuông góc với mặt dốc: $F_N = F_\perp$. Dọc theo mặt dốc, lực ma sát cân bằng với thành phần của trọng lượng dọc theo mặt dốc: $F_{f,s} = F_\parallel$.

::: example ex:frc-book-rest (Lực ma sát lên quyển sách nằm yên)
Quyển sách của @ex:frc-book-parts, khối lượng \qty{2.0}{kg}, nằm yên trên tấm ván dài \qty{1.0}{m} có đầu trên cao \qty{0.60}{m}. Tìm lực ma sát và phản lực pháp tuyến lên quyển sách. $\mu_s$ phải lớn ít nhất bằng bao nhiêu?

Dữ kiện: $m = \qty{2.0}{kg}$; $g = \const{g}$; $L = \qty{1.0}{m}$; $h = \qty{0.60}{m}$.

Ước lượng: các thành phần của trọng lượng khoảng \qty{12}{N} và \qty{16}{N}, nên lực ma sát và phản lực pháp tuyến cũng khoảng như vậy.

*Một vật:* quyển sách. *Các lực tác dụng lên nó:* trọng lượng, phản lực pháp tuyến của tấm ván và lực ma sát của tấm ván, @fig:frc-rest-fbd. *Một trục:* dọc theo mặt dốc, chiều dương hướng lên dốc; trục thứ hai vuông góc với mặt dốc. Cạnh đáy là
$$ d = \sqrt{L^2 - h^2} = \qty{0.80}{m} , $$
và trọng lượng là $F_g = m g = \qty{19.62}{N}$.

*Tổng và giải:* quyển sách nằm yên, nên hợp lực bằng không theo mỗi trục. Dọc theo mặt dốc, lực ma sát cân bằng với thành phần của trọng lượng dọc theo mặt dốc:
$$ F_{f,s} = F_g \frac{h}{L} = \qty{11.772}{N} \approx \qty{12}{N} , $$
hướng lên dốc. Theo phương vuông góc với mặt dốc, phản lực pháp tuyến cân bằng với thành phần còn lại:
$$ F_N = F_g \frac{d}{L} = \qty{15.696}{N} \approx \qty{16}{N} . $$
Theo @eq:frc-static, lực ma sát nghỉ chỉ lớn được như vậy khi $F_{f,s} \le \mu_s F_N$. Vậy $\mu_s$ phải ít nhất bằng
$$ \frac{F_{f,s}}{F_N} = \frac{h}{d} = 0{,}75 . $$

Đơn vị: các lực tính bằng niutơn, và tỉ số của hai lực không có đơn vị, đúng như hệ số ma sát phải thế.

Kiểm tra: phản lực pháp tuyến, \qty{15.7}{N}, nhỏ hơn trọng lượng, \qty{19.6}{N}, vì tấm ván chỉ đỡ thành phần của trọng lượng vuông góc với nó.
:::

Trên mặt dốc, phản lực pháp tuyến nhỏ hơn trọng lượng. Điều này trả lời câu hỏi còn bỏ ngỏ về cái cân trên mặt dốc, @fig:wgt-scale-slope. Cân sức khỏe trên mặt dốc đẩy bạn theo hướng vuông góc với mặt cân, nên nó chỉ $F_\perp$, không chỉ $F_g$. Xét mặt dốc lên cao \qty{7}{m} trên chiều dài \qty{25}{m}, nên cạnh đáy là \qty{24}{m} và $d/L = 0{,}96$. Với người \qty{70}{kg}, cân khi đó chỉ \qty{67.2}{kg}. Lực ma sát lên đế giày giữ người lại trước thành phần dọc theo mặt dốc.

## Độ nghiêng làm vật bắt đầu trượt

Khi bạn nâng từ từ đầu trên tấm ván, thành phần của trọng lượng dọc theo mặt dốc tăng lên. Lực ma sát giữ quyển sách phải tăng theo. Cùng lúc đó, thành phần vuông góc với mặt dốc giảm đi. Vì vậy phản lực pháp tuyến và lực ma sát nghỉ cực đại, $\mu_s F_N$, cũng giảm theo. Lực ma sát cần thiết và giới hạn của nó gặp nhau ở một độ nghiêng, @fig:frc-slip. Quá độ nghiêng này, tấm ván không giữ được quyển sách nữa, và quyển sách trượt.

::: figure fig:frc-slip {fig=s14-10-slip width=0.9}
Quyển sách của @ex:frc-book-rest, giờ nằm trên tấm ván dài \qty{1.0}{m} với $\mu_s = 0{,}50$, khi đầu trên tấm ván được nâng lên. Đường thẳng là lực ma sát cần để giữ quyển sách, $F_\parallel$. Đường cong là lực ma sát nghỉ cực đại, $\mu_s F_N$. Hãy nhìn điểm hai đường cắt nhau: quyển sách bắt đầu trượt ở đó.
:::

Lúc bắt đầu trượt, lực ma sát cần thiết bằng giới hạn, $F_g h/L = \mu_s F_g d/L$, và ta chia hai vế cho $F_g/L$:

$$ \mu_s = \frac{h}{d} . $$ {#eq:frc-slip}

Kết quả này đúng khi vật lúc đầu đứng yên và mặt dốc nghiêng dần từ từ. Lực ma sát nghỉ phải tăng tới giới hạn, như trong mô hình ở @sec:frc-friction, và vật phải trượt chứ không bị lật. Với quyển sách ở @fig:frc-slip, $\mu_s = 0{,}50$, nên quyển sách trượt khi $h/d = 0{,}50$. Trên tấm ván dài \qty{1.0}{m}, đó là chiều cao \qty{0.447}{m}, khi cả hai lực bằng \qty{8.77}{N}.

Độ nghiêng làm vật bắt đầu trượt có phụ thuộc vào quyển sách không? Trọng lượng và chiều dài tấm ván bị triệt tiêu trong @eq:frc-slip, nên chỉ độ nghiêng $h/d$ và hai bề mặt là quan trọng. Điều này trả lời phần Dự đoán ở đầu chương. Hai quyển sách chồng lên nhau cần lực ma sát gấp đôi, nhưng chúng cũng ép lên tấm ván mạnh gấp đôi. Chúng trượt ở cùng độ nghiêng với một quyển sách cùng loại.

Điều kiện bắt đầu trượt cũng là một cách đo $\mu_s$. Nghiêng từ từ tấm ván tới khi vật trượt, rồi đo $h$ và $d$ bằng thước, như @sec:frc-tilt-lab làm với ba bề mặt. Khi vật đã trượt, lực ma sát giảm xuống $\mu_k F_N$, dưới giới hạn, nên vật nhanh dần khi trượt đi. Trên mặt dốc thoải hơn, vật được gõ nhẹ cho chuyển động sẽ trượt với tốc độ đều khi $h/d = \mu_k$.

## Trượt xuống dốc

Vật trượt xuống mặt dốc chịu lực ma sát trượt. Lực này chống lại sự trượt, nên hướng lên dốc. Khi đó hợp lực dọc theo mặt dốc bằng thành phần của trọng lượng dọc theo mặt dốc trừ đi lực ma sát.

::: example ex:frc-slide-down (Gói hàng trên máng trượt)
Gói hàng khối lượng \qty{4.0}{kg} trượt xuống máng trượt thẳng dài \qty{2.5}{m}, đầu trên cao hơn đầu dưới \qty{1.5}{m}, @fig:frc-slide-down. Hệ số ma sát trượt là $\mu_k = 0{,}30$. Tìm gia tốc của gói hàng.

Dữ kiện: $m = \qty{4.0}{kg}$; $g = \const{g}$; $L = \qty{2.5}{m}$; $h = \qty{1.5}{m}$; $\mu_k = 0{,}30$.

Ước lượng: không có lực ma sát thì gia tốc là $g h/L$, khoảng \qty{6}{m/s^2}, và lực ma sát làm giảm đi một phần.

*Một vật:* gói hàng. *Các lực tác dụng lên nó:* trọng lượng, phản lực pháp tuyến của máng và lực ma sát trượt của máng, hướng lên dốc. *Một trục:* dọc theo mặt dốc, chiều dương hướng xuống dốc. Cạnh đáy là
$$ d = \sqrt{L^2 - h^2} = \qty{2.0}{m} , $$
và trọng lượng là $F_g = m g = \qty{39.24}{N}$. Thành phần của trọng lượng dọc theo mặt dốc là
$$ F_\parallel = F_g \frac{h}{L} = \qty{23.544}{N} . $$
Gói hàng không chuyển động theo phương vuông góc với máng, nên phản lực pháp tuyến cân bằng với thành phần vuông góc:
$$ F_N = F_g \frac{d}{L} = \qty{31.392}{N} . $$
Theo @eq:frc-kinetic, lực ma sát là
$$ F_{f,k} = \mu_k F_N = \qty{9.4176}{N} . $$

*Tổng:* $F_\text{net} = F_\parallel - F_{f,k} = \qty{14.1264}{N}$, hướng xuống dốc.

*Giải:*
$$ a = \frac{F_\text{net}}{m} = \qty{3.5316}{m/s^2} \approx \qty{3.5}{m/s^2} , $$
hướng xuống dốc.

Đơn vị: niutơn chia cho kilôgam cho $\mathrm{m/s^2}$.

Kiểm tra: kết quả dương, nên gói hàng nhanh dần. Nó nhỏ hơn \qty{5.9}{m/s^2}, gia tốc của gói hàng khi không có lực ma sát.
:::

::: figure fig:frc-slide-down {fig=s14-10-slide-down width=1}
Gói hàng của @ex:frc-slide-down. (a) Ba lực tác dụng lên gói hàng khi nó trượt xuống. Lực ma sát của máng trượt hướng lên dốc, ngược chiều sự trượt. (b) Các lực dọc theo mặt dốc, vẽ nằm ngang. Thành phần của trọng lượng dọc theo mặt dốc và lực ma sát, nối đầu với đuôi, cho hợp lực.
:::

Gói hàng nặng có trượt xuống nhanh hơn gói hàng nhẹ không? Ở đây khối lượng cũng bị triệt tiêu: viết mỗi lực theo $m g$, và bạn được $a = g\,(h - \mu_k d)/L$. Gói hàng nặng và gói hàng nhẹ cùng loại trượt xuống với cùng gia tốc. Điều này cần gói hàng tự bắt đầu trượt. Nếu $\mu_s$ lớn hơn $h/d = 0{,}75$, gói hàng sẽ nằm yên trên máng.

## Đẩy lên dốc

Để đẩy thùng hàng lên mặt dốc, bạn đẩy dọc theo mặt dốc, và thùng hàng trượt lên trên mặt dốc. Vì vậy lực ma sát trượt hướng xuống dốc, cùng chiều với thành phần của trọng lượng dọc theo mặt dốc. Lực ma sát luôn chống lại sự trượt của hai bề mặt lên nhau, không chống lại lực đẩy, @fig:frc-push-up.

::: example ex:frc-push-up (Thùng hàng được đẩy lên mặt dốc)
Người công nhân đẩy thùng hàng khối lượng \qty{30}{kg} lên mặt dốc dài \qty{2.6}{m} và cao \qty{1.0}{m}, với lực đẩy $F$ dọc theo mặt dốc. Thùng hàng chuyển động với tốc độ đều, và $\mu_k = 0{,}40$. Tìm lực đẩy.

Dữ kiện: $m = \qty{30}{kg}$; $g = \const{g}$; $L = \qty{2.6}{m}$; $h = \qty{1.0}{m}$; $\mu_k = 0{,}40$.

Ước lượng: trọng lượng khoảng \qty{300}{N}, và mặt dốc lên cao khoảng 0,4 chiều dài của nó. Vậy thành phần dọc theo mặt dốc hơn \qty{100}{N} một chút, và lực ma sát cộng thêm chừng ấy nữa.

*Một vật:* thùng hàng. *Các lực tác dụng lên nó:* trọng lượng; phản lực pháp tuyến của mặt dốc; lực ma sát của mặt dốc, hướng xuống dốc; và lực đẩy, hướng lên dốc. *Một trục:* dọc theo mặt dốc, chiều dương hướng lên dốc. Cạnh đáy là
$$ d = \sqrt{L^2 - h^2} = \qty{2.4}{m} , $$
và trọng lượng là $F_g = m g = \qty{294.3}{N}$. Hai thành phần của trọng lượng là
$$ F_\parallel = F_g \frac{h}{L} = \qty{113.19}{N} , \qquad F_\perp = F_g \frac{d}{L} = \qty{271.66}{N} . $$
Theo phương vuông góc với mặt dốc, phản lực pháp tuyến cân bằng với $F_\perp$, nên $F_N = \qty{271.66}{N}$. Lực ma sát là
$$ F_{f,k} = \mu_k F_N = \qty{108.66}{N} . $$

*Tổng và giải:* tốc độ đều, nên hợp lực bằng không (@law:inr-first-law). Dọc theo mặt dốc, lực đẩy cân bằng với hai lực hướng xuống dốc:
$$ F = F_\parallel + F_{f,k} = \qty{221.86}{N} \approx \qty{220}{N} . $$

Đơn vị: mọi số hạng đều tính bằng niutơn.

Kiểm tra: lực đẩy nhỏ hơn trọng lượng, \qty{294}{N}, là lực cần để nâng thẳng thùng hàng lên. Lực đẩy lớn hơn \qty{113}{N}, lực cần trên mặt dốc không có ma sát.
:::

::: figure fig:frc-push-up {fig=s14-10-push-up width=1}
Thùng hàng của @ex:frc-push-up. (a) Bàn tay đẩy thùng hàng lên mặt dốc, dọc theo bề mặt dốc. (b) Bốn lực tác dụng lên thùng hàng, theo cùng một tỉ lệ. Lúc này lực ma sát của mặt dốc hướng xuống dốc. (c) Các lực dọc theo mặt dốc, vẽ nằm ngang. Thành phần của trọng lượng dọc theo mặt dốc và lực ma sát, nối đầu với đuôi, dài bằng lực đẩy.
:::

Vì sao lại dùng mặt dốc? Nó giúp bạn nâng vật bằng lực nhỏ hơn trọng lượng, kể cả khi có ma sát. Cái giá là quãng đường dài hơn. Tập S15 biến điều này thành khái niệm công, và cũng viết các thành phần của trọng lượng theo góc của mặt dốc. Chương 13 nối hai khối vật bằng sợi dây vắt qua ròng rọc, với một khối nằm trên mặt dốc.

::: check chk:frc-on-a-slope
1. Cái hộp trọng lượng \qty{10}{N} nằm yên trên tấm ván có $h/L = 0{,}60$ và $d/L = 0{,}80$. Tìm lực ma sát và phản lực pháp tuyến lên hộp.
2. Đồng xu bắt đầu trượt khi tấm ván cao \qty{0.30}{m} trên cạnh đáy \qty{0.60}{m}. Tìm $\mu_s$ giữa đồng xu và tấm ván.
3. Đồng xu cùng loại, khối lượng gấp đôi, nằm trên cùng tấm ván. Nó trượt ở độ nghiêng $h/d$ bằng bao nhiêu?
4. Cái hộp trượt xuống mặt dốc với tốc độ đều, và mặt dốc có $h/d = 0{,}25$. Tìm $\mu_k$.
5. Khi thùng hàng được đẩy lên mặt dốc, lực ma sát của mặt dốc hướng theo chiều nào? Khi thùng hàng trượt xuống thì sao?
:::
