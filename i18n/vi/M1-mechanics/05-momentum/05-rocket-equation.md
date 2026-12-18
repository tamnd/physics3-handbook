---
title: Phương trình tên lửa
source: content/M1-mechanics/05-momentum/05-rocket-equation.md
source_hash: "1fee45f5"
translator: agent:m1ch05
reviewed_by: ""
---

Một tên lửa trong vũ trụ không có gì để đẩy vào. Nó đẩy vào chính khí phụt của nó. Động cơ ném khí nóng về phía sau với tốc độ lớn, và theo định luật 3 Newton, khí đẩy tên lửa về phía trước. Tổng động lượng của tên lửa và khí phụt không đổi, nên tên lửa nhận được đúng phần động lượng mà khí mang về phía sau. Mục này tìm xem tên lửa có thể đạt tốc độ bao nhiêu, rồi kiểm tra kết quả trên tầng thứ nhất của tên lửa Saturn V đã phóng Apollo 11.

## Lực đẩy phản lực

Xét một tên lửa khối lượng $m$ chuyển động với tốc độ $v$ trên một đường thẳng, và động cơ của nó phụt khí ra với tốc độ $u$ so với tên lửa. Đại lượng $u$ này là tốc độ phụt khí. @fig:rocket-derivation vẽ tên lửa và khí phụt tại $t$ và tại $t + \mathrm{d}t$.

::: figure fig:rocket-derivation {fig=m1-05-rocket-derivation width=1}
Tên lửa tại thời điểm $t$ (phía trên), với khối lượng $m$ và tốc độ $v$. Tại thời điểm $t + \mathrm{d}t$ (phía dưới), tên lửa có khối lượng $m + \mathrm{d}m$ và tốc độ $v + \mathrm{d}v$, còn lượng khí nó vừa phụt ra, khối lượng $-\mathrm{d}m$, chuyển động với tốc độ $v - u$. Ở đây $\mathrm{d}m < 0$. Đường biên nét đứt chứa cùng các hạt ấy trong cả hai hình.
:::

Khí rời tên lửa với vận tốc $w = v - u$, nên $w - v = -u$. Thay vào @eq:changing-mass:
$$ m\frac{\mathrm{d}v}{\mathrm{d}t} = F_\text{ext} - u\frac{\mathrm{d}m}{\mathrm{d}t}. $$ {#eq:rocket-motion}
Khối lượng giảm, nên $\mathrm{d}m/\mathrm{d}t < 0$, và số hạng cuối dương. Nó tác dụng lên tên lửa như một lực hướng về phía trước. Số hạng này là **lực đẩy phản lực** của động cơ, $F_\text{thrust} = u\,\lvert\mathrm{d}m/\mathrm{d}t\rvert$: tốc độ phụt khí nhân với khối lượng mà động cơ phụt ra mỗi giây. Khí phụt nhanh và lưu lượng khối lượng lớn đều cho lực đẩy lớn.

Tầng thứ nhất của Saturn V có năm động cơ F-1, đốt dầu hỏa trong oxy lỏng. Báo cáo cho hiệu năng của chúng khi bay, đã quy về điều kiện chuẩn ở mực nước biển: mỗi động cơ phụt ra $2{,}59\ \mathrm{t}$ khí mỗi giây với tốc độ $u = 2{,}59\ \mathrm{km/s}$, cho lực đẩy $6{,}72\ \mathrm{MN}$ [@msfc1969, Table 5-1]. Năm động cơ cho $33{,}6\ \mathrm{MN}$. Lúc rời bệ phóng, tên lửa có khối lượng $2{,}90 \times 10^6\ \mathrm{kg}$ và trọng lượng $28{,}4\ \mathrm{MN}$. Ở thời điểm bắt đầu chuyển động, các gia tốc kế trên tên lửa đo được $10{,}47\ \mathrm{m/s^2}$ [@msfc1969, Table 4-1]. Gia tốc kế không cảm nhận được trọng lực, nên số này là lực đẩy tác dụng lên tên lửa chia cho khối lượng của nó: $(10{,}47\ \mathrm{m/s^2})(2{,}90 \times 10^6\ \mathrm{kg}) = 30{,}4\ \mathrm{MN}$, chỉ lớn hơn trọng lượng 7 phần trăm. Lúc đầu tên lửa bay lên chậm, với gia tốc khoảng $0{,}7\ \mathrm{m/s^2}$.

## Phương trình tên lửa

Trong không gian tự do, xa mọi vật khác, không có ngoại lực nào.

::: derivation der:rocket-equation (Phương trình tên lửa)
Một tên lửa không chịu ngoại lực phụt khí với tốc độ phụt khí không đổi $u$. Trong khi khối lượng của nó giảm từ $m_0$ xuống $m_1$, tốc độ của nó tăng thêm
$$ \Delta v = u \ln\frac{m_0}{m_1}. $$ {#eq:rocket}
:::

::: proof
Với $F_\text{ext} = 0$, @eq:rocket-motion cho $m\,\mathrm{d}v = -u\,\mathrm{d}m$, nên $\mathrm{d}v = -u\,\mathrm{d}m/m$. Tốc độ là một hàm của khối lượng. Lấy tích phân từ khối lượng $m_0$ đến khối lượng $m_1$: $v_1 - v_0 = -u\,(\ln m_1 - \ln m_0) = u\ln(m_0/m_1)$.
:::

Đây là **phương trình tên lửa**. Konstantin Tsiolkovsky công bố nó năm 1903, trong một bài báo về du hành vũ trụ bằng tên lửa [@tsiolkovsky1965]. Tỉ số $m_0/m_1$ giữa khối lượng lúc đầu và khối lượng lúc cuối là tỉ số khối lượng. Có ba điều đáng chú ý. Thứ nhất, thời gian không có mặt trong phương trình: đốt nhanh hay đốt chậm đều cho cùng một $\Delta v$. Thứ hai, tốc độ cuối có thể lớn hơn $u$. Khi đó khí chuyển động về phía trước trong hệ quy chiếu của ta, nhưng vẫn chuyển động về phía sau so với tên lửa. Thứ ba, tốc độ chỉ tăng theo lôgarit của tỉ số khối lượng. Mỗi lần tăng thêm một lượng $u$ của tốc độ, tỉ số khối lượng phải nhân thêm $e \approx 2{,}7$.

::: example ex:stage-dv (Tốc độ của một tầng)
Một tầng tên lửa đốt dầu hỏa với $u = 2{,}6\ \mathrm{km/s}$, và ba phần tư khối lượng ban đầu của nó là nhiên liệu và oxy, nên tỉ số khối lượng bằng 4. Theo @eq:rocket, trong không gian tự do nó nhận thêm $\Delta v = (2{,}6\ \mathrm{km/s})\ln 4 = 3{,}6\ \mathrm{km/s}$. Một quỹ đạo thấp cần $7{,}8\ \mathrm{km/s}$, tức là $3{,}0\,u$, và cần tỉ số khối lượng $e^{3{,}0} = 20$. Khi đó 95 phần trăm tên lửa là nhiên liệu, còn bồn chứa, động cơ và tải trọng phải chia nhau 5 phần trăm còn lại. Không một tầng đơn lẻ nào kiểu này lên được quỹ đạo.
:::

@fig:rocket-dv-vs-mass-ratio vẽ @eq:rocket theo thang lôgarit của tỉ số khối lượng; trên thang đó nó là một đường thẳng.

::: figure fig:rocket-dv-vs-mass-ratio {fig=m1-05-rocket-dv-vs-mass-ratio interactive=rocket-dv-vs-mass-ratio width=1}
Tốc độ cuối theo tỉ số giữa khối lượng ban đầu và tải trọng, trên thang lôgarit, với $u = 2{,}6\ \mathrm{km/s}$. Đường nét đứt là @eq:rocket cho một tên lửa không có bồn chứa hay động cơ. Các đường liền ứng với một, hai và ba tầng bằng nhau, mỗi tầng có một phần mười khối lượng là bồn chứa và động cơ. Một tầng không bao giờ vượt quá $u\ln 10 = 6{,}0\ \mathrm{km/s}$. Nhiều tầng thì đạt tới tốc độ của quỹ đạo thấp. Trong hình động, bạn đặt $u$, tỉ số khối lượng và số tầng.
:::

## Trọng lực và lực cản

Một tên lửa rời mặt đất chịu trọng lượng $m g$ và lực cản của không khí $F_D$. Với tên lửa bay thẳng đứng lên, @eq:rocket-motion trở thành
$$ m\frac{\mathrm{d}v}{\mathrm{d}t} = u\left\lvert\frac{\mathrm{d}m}{\mathrm{d}t}\right\rvert - m g - F_D. $$
Tên lửa chỉ bay lên khi lực đẩy lớn hơn trọng lượng. Bỏ qua lực cản, và cho động cơ đốt trong thời gian $t_b$. Trọng lực lấy đi $g\,\mathrm{d}t$ tốc độ trong mỗi $\mathrm{d}t$, nên cuối cùng tên lửa đạt
$$ \Delta v = u\ln\frac{m_0}{m_1} - g\,t_b. $$ {#eq:rocket-gravity}
@exr:rocket-gravity yêu cầu bạn chứng minh công thức này. Số hạng $g\,t_b$ là tổn hao do trọng lực. Nó tăng theo thời gian đốt, nên tên lửa đốt nhiên liệu thật nhanh. Một tên lửa thật nghiêng dần từ phương thẳng đứng về phương ngang khi lên cao. Khi đó chỉ thành phần của trọng lượng dọc theo quỹ đạo làm nó chậm lại, và tổn hao nhỏ hơn $g\,t_b$. Lực cản lấy đi tốc độ chủ yếu trong hai phút đầu, khi không khí còn đặc. Với một tên lửa lớn, tổn hao do lực cản nhỏ hơn nhiều so với tổn hao do trọng lực.

## Các tầng

Một tên lửa đã đốt hết nửa nhiên liệu vẫn phải mang theo nửa bồn rỗng. Một tầng sẽ bỏ bồn chứa và động cơ của nó khi đã cạn, và tầng tiếp theo bắt đầu với ít khối lượng chết hơn. @fig:staging so sánh một tầng với hai tầng.

::: figure fig:staging {fig=m1-05-staging width=1}
Một tầng so với hai tầng, cùng lượng nhiên liệu và cùng $u = 2{,}6\ \mathrm{km/s}$. Một tải trọng $1\ \mathrm{t}$ đặt trên $20\ \mathrm{t}$ tên lửa, và một phần mười của mỗi tầng là bồn chứa và động cơ. Phía trên: một tầng đốt từ $21\ \mathrm{t}$ xuống $3\ \mathrm{t}$, tỉ số khối lượng 7, và đạt $5{,}06\ \mathrm{km/s}$. Phía dưới: tầng thứ nhất nặng $15\ \mathrm{t}$ đốt từ $21\ \mathrm{t}$ xuống $7{,}5\ \mathrm{t}$ rồi bỏ lại $1{,}5\ \mathrm{t}$; tầng thứ hai đốt từ $6\ \mathrm{t}$ xuống $1{,}5\ \mathrm{t}$. Hai tỉ số khối lượng là 2,8 và 4, và tên lửa đạt $6{,}28\ \mathrm{km/s}$.
:::

Hai tầng trên @fig:staging dùng cùng nhiên liệu và cùng động cơ như tầng đơn. Chúng đạt thêm $1{,}2\ \mathrm{km/s}$, vì tầng thứ hai không phải đẩy các bồn rỗng của tầng thứ nhất. Mỗi tầng góp một số hạng $u\ln(m_0/m_1)$ của riêng nó, và tốc độ cuối là tổng các số hạng đó. Saturn V có ba tầng. Tầng thứ hai và thứ ba của nó đốt hydro lỏng, loại nhiên liệu cho khí phụt nhanh hơn.

## Tầng thứ nhất của Saturn V

@eq:rocket mô tả một tên lửa thật tốt đến đâu? Báo cáo đánh giá chuyến bay AS-506, tức tên lửa Saturn V của Apollo 11, cho khối lượng của tên lửa và tốc độ của nó tại mỗi sự kiện của chuyến bay [@msfc1969]. Tầng thứ nhất cháy từ lúc rời bệ, tại thời điểm $0{,}3\ \mathrm{s}$ tính theo đồng hồ chuyến bay, đến lúc tắt bốn động cơ cuối cùng tại $161{,}6\ \mathrm{s}$. Trong khoảng thời gian đó, khối lượng giảm từ $2\,899\,008\ \mathrm{kg}$ xuống $827\,292\ \mathrm{kg}$ [@msfc1969, Table 20-1]. Tỉ số khối lượng là 3,504, và lôgarit của nó là 1,254. Với tốc độ phụt khí trung bình của năm động cơ F-1, $u = 2{,}594\ \mathrm{km/s}$, @eq:rocket cho $\Delta v = 3{,}25\ \mathrm{km/s}$.

Báo cáo cho tốc độ trong hệ quy chiếu gắn với không gian của nó: gốc đặt ở tâm Trái Đất, còn các trục giữ nguyên hướng so với các vì sao trong khi Trái Đất quay. Với một chuyến bay vài phút, hệ này là hệ quy chiếu quán tính. Trong hệ đó, lúc rời bệ, bệ phóng đã chuyển động về phía đông với tốc độ $408\ \mathrm{m/s}$ do Trái Đất quay, ở vĩ độ $28{,}6^\circ$. Lúc tắt động cơ, tốc độ là $2764{,}1\ \mathrm{m/s}$ [@msfc1969, Table 4-2]. Vậy tốc độ đã tăng thêm $2{,}36\ \mathrm{km/s}$, chứ không phải $3{,}25\ \mathrm{km/s}$. @eq:rocket nói về độ biến thiên của vận tốc, một vectơ. Tên lửa xuất phát với vận tốc của bệ phóng, hướng đúng về phía đông, và lúc tắt động cơ nó bay chếch $19{,}1^\circ$ so với phương ngang, theo hướng lệch $75{,}4^\circ$ về phía đông so với hướng bắc. Hai vận tốc này không song song, nên độ lớn của độ biến thiên vận tốc, $2{,}40\ \mathrm{km/s}$, lớn hơn một chút so với độ tăng của tốc độ. Ta so sánh các tốc độ, như báo cáo làm; nếu dùng vectơ, tổn hao mà ta tìm ở dưới sẽ nhỏ đi khoảng $0{,}04\ \mathrm{km/s}$. @fig:saturn-v-stage1 so sánh mô hình với số liệu.

::: figure fig:saturn-v-stage1 {fig=m1-05-saturn-v-stage1 width=1}
Tầng thứ nhất của AS-506. Bên trái: khối lượng của tên lửa theo thời gian, lấy từ báo cáo, với thanh sai số 0,5 phần trăm, là độ lệch lớn nhất giữa khối lượng thực và khối lượng dự báo mà báo cáo đưa ra. Bên phải: tốc độ trong hệ quy chiếu gắn với không gian. Các điểm lấy từ báo cáo; thanh của chúng là độ lệch giữa tốc độ thực và tốc độ dự báo, vì báo cáo không cho độ bất định. Đường cong phía trên là phương trình tên lửa tính từ số liệu khối lượng với $u = 2{,}594\ \mathrm{km/s}$. Đường cong phía dưới trừ đi toàn bộ tổn hao do trọng lực $g t$ của một chuyến bay thẳng đứng, với $g = 9{,}81\ \mathrm{m/s^2}$. Số liệu nằm giữa hai đường.
:::

Khoảng $0{,}9\ \mathrm{km/s}$ của tốc độ lí tưởng, tức 28 phần trăm, bị mất. Phần lớn là do trọng lực. Toàn bộ tổn hao $g t$ của một chuyến bay thẳng đứng, với $g = 9{,}81\ \mathrm{m/s^2}$, sẽ là $1{,}58\ \mathrm{km/s}$. Tổn hao thực do trọng lực nhỏ hơn, vì hai lí do. Tên lửa nghiêng dần, và lúc tắt động cơ quỹ đạo của nó chỉ còn chếch $19^\circ$ so với phương ngang; chỉ thành phần của trọng lượng dọc theo quỹ đạo làm nó chậm lại. Và $g$ giảm theo độ cao: ở $66\ \mathrm{km}$ nó nhỏ hơn 2 phần trăm. Vậy $g t$ là một cận trên. Lực cản lấy đi phần còn lại. Số liệu nằm giữa hai đường cong của @fig:saturn-v-stage1, đúng như mô hình đòi hỏi. @lab:saturn-v hướng dẫn bạn đi qua toàn bộ bộ số liệu.
