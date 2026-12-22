---
title: Công suất của một lần nhảy
source: content/B1-physics-of-everyday-things/02-running-and-jumping/02-jmp-power.md
source_hash: "d35565f4"
translator: agent
reviewed_by: ""
---

Độ cao của một lần nhảy phụ thuộc vào năng lượng mà pha đẩy cho khối tâm. Thời gian của pha đẩy không có mặt trong @eq:jmp-push-height. Nhưng thời gian quan trọng đối với các cơ. Một cơ chỉ có thể cho một lượng năng lượng có hạn trong mỗi giây, và một pha đẩy dài một phần tư giây phải cho năng lượng của nó nhanh. Trong thể thao và trong y học, công suất của một lần nhảy là một số đo tiêu chuẩn cho sức mạnh của chân. Trong mục này chúng ta tìm công suất từ một bản ghi bàn đo lực, rồi chỉ từ một độ cao nhảy và một khối lượng cơ thể.

## Công suất của lực của mặt đất

Sàn không sinh công lên bàn chân, vì bàn chân không chuyển động. Vậy chúng ta nói tới công suất nào? Chúng ta nói tới tốc độ mà khối tâm nhận thêm cơ năng. Các cơ cung cấp năng lượng này, và phản lực của mặt đất là lực truyền nó tới khối tâm.

::: derivation der:jmp-power (Công suất mà khối tâm nhận)
Gọi $v$ là vận tốc thẳng đứng của khối tâm và $y$ là độ cao của nó. Định luật hai Newton theo phương thẳng đứng là $m\,\mathrm{d}v/\mathrm{d}t = F_\mathrm{N} - mg$. Nhân hai vế với $v = \mathrm{d}y/\mathrm{d}t$:
$$ m v \frac{\mathrm{d}v}{\mathrm{d}t} + mg\frac{\mathrm{d}y}{\mathrm{d}t} = F_\mathrm{N} v . $$
Vế trái là tốc độ biến thiên của $\tfrac12 m v^2 + mgy$. Vậy
$$ P = F_\mathrm{N}\, v = \frac{\mathrm{d}}{\mathrm{d}t}\left(\tfrac12 m v^2 + mgy\right) . $$ {#eq:jmp-power-cm}
:::

@eq:jmp-power-cm có dạng $P = \mathbf{F}\cdot\mathbf{v}$ của @eq:power-force-velocity, với vận tốc của khối tâm thay cho vận tốc của điểm mà lực tác dụng. Nó đúng cho một lần nhảy thẳng đứng không có không khí. Khi cơ thể đi xuống, $v < 0$ và $P < 0$: chân lấy năng lượng ra khỏi khối tâm, như một cái phanh. Khi cơ thể đi lên, $P > 0$.

Một bàn đo lực cho $F_\mathrm{N}$, và tích phân của $(F_\mathrm{N} - mg)/m$ theo thời gian cho $v$, từ trạng thái đứng yên lúc bắt đầu. Tích của chúng là công suất. @fig:jmp-power-time cho thấy nó với bản ghi mô hình của @fig:jmp-opening.

::: figure fig:jmp-power-time {fig=b1-02-power-time width=0.9}
Công suất $P = F_\mathrm{N} v$ mà khối tâm nhận, với bản ghi mô hình của @fig:jmp-opening, từ lúc bắt đầu nhún tới lúc rời đất. Công suất âm khi cơ thể đi xuống và dương từ đáy của pha nhún, ở $\qty{0.865}{s}$, tới lúc rời đất, ở $\qty{1.10}{s}$. Đường nét đứt là công suất trung bình của pha đẩy, từ đáy tới lúc rời đất.
:::

Đường cong có ba phần. Trong pha nhún và pha hãm, công suất âm, với cực tiểu $\qty{-1.31}{kW}$ ở $\qty{0.80}{s}$. Ở đáy của pha nhún, vận tốc bằng không, và công suất cũng vậy. Sau đó công suất tăng tới một đỉnh $\qty{4.49}{kW}$ ở $\qty{1.05}{s}$, $\qty{0.048}{s}$ trước lúc rời đất, và giảm về không lúc rời đất, nơi lực bằng không.

Đỉnh tới muộn trong pha đẩy. Lực lớn nhất ở đầu pha đẩy, nhưng lúc đó tốc độ nhỏ. Gần lúc rời đất tốc độ lớn, nhưng lực giảm. Tích của chúng lớn nhất ở giữa hai thời điểm đó.

## Công suất trung bình và công suất đỉnh

Công suất trung bình của pha đẩy là năng lượng mà pha đẩy cho, chia cho thời gian đẩy. Từ đáy của pha nhún, ở trạng thái đứng yên, tới lúc rời đất, khối tâm nhận thêm động năng $\tfrac12 m v_0^2$ và thế năng $mgd$. Với $\tfrac12 m v_0^2 = mgh$, năng lượng của pha đẩy là $mg(d + h)$. Với bản ghi mô hình, $d = \qty{0.401}{m}$ và $h = \qty{0.401}{m}$, nên năng lượng là $\qty{551.1}{J}$. Thời gian đẩy là $t_\mathrm{p} = \qty{0.2355}{s}$, và công suất trung bình là $\qty{2.34}{kW}$. Công suất đỉnh gần gấp đôi công suất trung bình.

::: example ex:jmp-push-power (Công suất của một pha đẩy với lực không đổi)
Lấy lần bật nhảy từ tư thế khuỵu gối của @ex:jmp-impulse: một người có $m = \qty{70}{kg}$, một lực không đổi $\bar F = 2{,}0\,mg$ trong $t_\mathrm{p} = \qty{0.30}{s}$ từ trạng thái đứng yên. Nó cho tốc độ rời đất $v_0 = \qty{2.943}{m/s}$ và quãng đường đẩy $d = \qty{0.44145}{m}$. Tìm năng lượng của pha đẩy, công suất trung bình và công suất đỉnh.

Lực là $\bar F = 2{,}0 \times \qty{70}{kg} \times \const{g} = \qty{1373.4}{N}$. Năng lượng của pha đẩy là $\bar F d = \qty{1373.4}{N} \times \qty{0.44145}{m} = \qty{606.3}{J}$. Kiểm tra: $\tfrac12 m v_0^2 = \qty{303.14}{J}$ và $mgd = \qty{303.14}{J}$, và tổng là cùng giá trị $\qty{606.3}{J}$. Công suất trung bình là
$$ \bar P = \frac{\qty{606.3}{J}}{\qty{0.30}{s}} = \qty{2.02}{kW} . $$
Theo @eq:jmp-power-cm, công suất ở mỗi thời điểm là $\bar F v$. Tốc độ tăng đều tới $v_0$, nên công suất lớn nhất lúc rời đất:
$$ P_\mathrm{peak} = \bar F v_0 = \qty{1373.4}{N} \times \qty{2.943}{m/s} = \qty{4.04}{kW} . $$
Với một lực không đổi, công suất đỉnh đúng bằng hai lần công suất trung bình, vì tốc độ trung bình là $v_0/2$. Tính trên mỗi kilôgam khối lượng cơ thể, công suất đỉnh là $\qty{57.7}{W/kg}$.
:::

Một lực thật giảm về không lúc rời đất, nên đỉnh của một pha đẩy thật tới trước lúc rời đất, như trong @fig:jmp-power-time. Tỉ số của công suất đỉnh và công suất trung bình cũng gần bằng 2 với bản ghi mô hình: $4{,}49/2{,}34 = 1{,}92$.

Công suất và độ cao đo những thứ khác nhau. Hai người có cùng độ cao nhảy có thể có công suất khác nhau: người nặng hơn nâng nhiều khối lượng hơn, và người có pha đẩy ngắn hơn cho cùng năng lượng trong thời gian ngắn hơn. Một huấn luyện viên muốn biết công suất của chân cần biết khối lượng và thời gian, không chỉ độ cao.

## Công suất từ độ cao và khối lượng

Một bàn đo lực thì đắt, và một bài kiểm tra nhảy trong phòng tập hoặc trường học chỉ có một bức tường và một thước dây. Sayers và các cộng sự đã đo công suất đỉnh của 108 người trẻ trưởng thành trên một bàn đo lực [@sayers1999]. Nhóm có 59 nam và 49 nữ, là các vận động viên đại học và sinh viên ngành giáo dục thể chất. Cùng lúc đó, mỗi người làm bài kiểm tra bật nhảy chạm tay của @sec:jmp-standing-jump. Các tác giả khớp một đường thẳng theo hai biến với các lần bật nhảy từ tư thế khuỵu gối của họ. Với điểm số bật nhảy chạm tay $h$ tính bằng xentimét và khối lượng cơ thể $m$ tính bằng kilôgam, công suất đỉnh tính bằng oát là
$$ P_\mathrm{peak} = \left(60.7\,\frac{h}{\mathrm{cm}} + 45.3\,\frac{m}{\mathrm{kg}} - 2055\right)\mathrm{W} . $$ {#eq:jmp-sayers}
Sai số chuẩn của ước lượng là $\qty{355}{W}$. Một phương trình dùng cho cả nam và nữ.

@eq:jmp-sayers là một phép khớp, không phải một định luật vật lí. Nó có các điều kiện sau.

- Độ cao là điểm số bật nhảy chạm tay, không phải độ nâng của khối tâm sau khi rời đất. Với bản ghi mô hình của @sec:jmp-standing-jump, điểm số lớn hơn độ nâng sau khi rời đất khoảng một phần tư.
- Lần nhảy là bật nhảy từ tư thế khuỵu gối. Với bật nhảy có nhún, các tác giả tìm được một phép khớp kém hơn, vì mỗi người nhún theo một cách khác nhau.
- Những người được đo giống những người trong mẫu: người trẻ trưởng thành với khối lượng cơ thể từ khoảng $\qty{45}{kg}$ tới $\qty{109}{kg}$. Các giới hạn này là khối lượng trung bình của nữ trừ hai độ lệch chuẩn và khối lượng trung bình của nam cộng hai độ lệch chuẩn.
- Công suất có độ bất định khoảng $\qty{355}{W}$ cho một người.

Ngoài khoảng của nó, phép khớp không còn đúng. Với một đứa trẻ $\qty{20}{kg}$ nhảy được $\qty{10}{cm}$, nó cho $\qty{-542}{W}$, một giá trị không có nghĩa: một pha đẩy nâng cơ thể lên không thể có công suất đỉnh âm. Một đường thẳng khớp với dữ liệu trong một khoảng không nhất thiết khớp ở ngoài khoảng đó.

::: example ex:jmp-sayers (Công suất đỉnh từ một bài kiểm tra nhảy)
Một sinh viên $\qty{70}{kg}$ đạt $\qty{45}{cm}$ trong bài kiểm tra bật nhảy chạm tay với một lần bật nhảy từ tư thế khuỵu gối. Ước lượng công suất đỉnh của chân.

Theo @eq:jmp-sayers,
$$ P_\mathrm{peak} = (60.7 \times 45 + 45.3 \times 70 - 2055)\,\mathrm{W} = (2731.5 + 3171 - 2055)\,\mathrm{W} = \qty{3.85}{kW} . $$
Với sai số chuẩn, công suất đỉnh thật của sinh viên này có lẽ nằm giữa khoảng $\qty{3.49}{kW}$ và $\qty{4.20}{kW}$. Tính trên mỗi kilôgam khối lượng cơ thể, ước lượng là $\qty{55.0}{W/kg}$. Sinh viên và khối lượng nằm trong khoảng của mẫu, nên phép khớp áp dụng được.
:::

@fig:jmp-sayers cho thấy @eq:jmp-sayers với ba điểm số, cùng với khoảng khối lượng của mẫu.

::: figure fig:jmp-sayers {fig=b1-02-sayers width=0.8}
Công suất đỉnh của một lần bật nhảy từ tư thế khuỵu gối theo hệ thức của Sayers và các cộng sự (@eq:jmp-sayers), theo khối lượng cơ thể, với các điểm số bật nhảy chạm tay $\qty{30}{cm}$, $\qty{45}{cm}$ và $\qty{60}{cm}$. Dải tô màu là khoảng khối lượng cơ thể của mẫu, từ khoảng $\qty{45}{kg}$ tới $\qty{109}{kg}$; ngoài dải, các đường là phép ngoại suy. Chấm là @ex:jmp-sayers.
:::

Chúng ta có thể thử phép khớp trên bản ghi mô hình, một cách thận trọng. Nếu bàn tay giữ độ cao của nó so với khối tâm, lần nhảy mô hình có điểm số chạm tay khoảng $\qty{51.1}{cm}$, từ @sec:jmp-standing-jump. Với $\qty{70}{kg}$, @eq:jmp-sayers cho $\qty{4.22}{kW}$. Đỉnh của @fig:jmp-power-time là $\qty{4.49}{kW}$. Hiệu số là 6 phần trăm, nhỏ hơn một sai số chuẩn. Phép khớp đến từ các lần bật nhảy từ tư thế khuỵu gối, nhưng mô hình là một lần bật nhảy có nhún, và điểm số chạm tay của nó là một ước lượng. Vậy sự phù hợp này là một phép kiểm tra thô, không phải một phép thử.

## Công suất trên mỗi kilôgam cơ

Không phải toàn bộ cơ thể tham gia đẩy. Công suất đến từ các cơ duỗi hông, đầu gối và cổ chân. Gọi $\phi$ là phần khối lượng cơ thể nằm trong các cơ này. Làm giá trị mô hình, chúng ta lấy $\phi = 0{,}20$; phần thật khác nhau giữa người này và người khác, và giá trị này là một giả thiết, không phải một phép đo. Với sinh viên của @ex:jmp-sayers, các cơ là $0{,}20 \times \qty{70}{kg} = \qty{14}{kg}$, và công suất đỉnh trên mỗi kilôgam cơ là
$$ \frac{\qty{3848}{W}}{\qty{14}{kg}} = \qty{275}{W/kg} . $$
Với đỉnh của bản ghi mô hình, nó là $\qty{4491}{W}/\qty{14}{kg} = \qty{321}{W/kg}$. Các giá trị này gần công suất trên mỗi kilôgam lớn nhất từng đo được ở bất kì cơ nào. Trong một lần cất cánh, cơ bay của chim cút cho trung bình $\qty{390}{W/kg}$, và các bó sợi cơ trong phòng thí nghiệm cho nhiều nhất $\qty{433}{W/kg}$ [@askew2001]. Một người bật nhảy tại chỗ dùng các cơ của chân gần giới hạn của chúng.

Con số này là điểm bắt đầu của lập luận trong @sec:jmp-scaling. Một con vật nhỏ có chân ngắn, nên quãng đường đẩy của nó ngắn và thời gian đẩy của nó ngắn. Để cho cùng năng lượng trên mỗi kilôgam trong một thời gian ngắn hơn nhiều, nó cần một công suất trên mỗi kilôgam cơ lớn hơn nhiều. Không cơ nào có thể cho công suất đó. Bọ chét và châu chấu giải bài toán này theo một cách khác, như mục đó cho thấy.

::: check chk:jmp-power
1. Vì sao công suất của @eq:jmp-power-cm âm trong pha nhún? Năng lượng đi đâu?
2. Một sinh viên $\qty{80}{kg}$ đạt $\qty{50}{cm}$ trong một bài kiểm tra bật nhảy chạm tay từ tư thế khuỵu gối. Ước lượng công suất đỉnh bằng @eq:jmp-sayers. Sinh viên này có nằm trong khoảng của phép khớp không?
3. Một người $\qty{60}{kg}$ đẩy với một lực không đổi $2{,}5\,mg$ trên $\qty{0.35}{m}$ từ trạng thái đứng yên. Tìm độ cao của lần nhảy, năng lượng của pha đẩy và công suất đỉnh.
4. Vì sao @eq:jmp-sayers không áp dụng cho một đứa trẻ $\qty{25}{kg}$? Bạn sẽ đo gì thay cho nó?
5. Trong @fig:jmp-power-time, vì sao công suất bằng không ở đáy của pha nhún, dù lực ở đó lớn hơn hai lần trọng lượng?
:::
