---
title: Quãng đường dừng
source: content/B1-physics-of-everyday-things/12-safety/01-saf-stopping.md
source_hash: "f36d2e2f"
translator: agent
reviewed_by: ""
---

Vụ va chạm an toàn nhất là vụ không bao giờ xảy ra. Người lái thấy nguy hiểm phía trước phải làm hai việc: nhận ra nó, và phanh. M1 đã tính quãng đường mà cả hai việc ấy chiếm, cho một chiếc xe chạy $\qty{50}{km/h}$ (@ex:braking). Mục này đưa vào những con số của người lái thật và mặt đường thật. Rồi nó đặt ra một câu hỏi mà riêng quãng đường dừng không cho thấy: khi xe không dừng kịp, nó va vào với tốc độ bao nhiêu?

## Hai phần của một lần dừng xe

Người lái thấy một đứa trẻ bước ra đường. Trong một khoảng thời gian $t_\mathrm{r}$, gọi là [thời gian phản ứng]{.idx}, xe vẫn chạy với tốc độ $v$ của nó. Trong thời gian đó xe đi được quãng đường phản ứng $v t_\mathrm{r}$. Sau đó phanh bắt đầu tác dụng, và xe chậm dần với gia tốc hãm $a$ cho tới khi dừng. Theo @eq:const-a-speed của M1, xe đi thêm quãng đường phanh $v^2/(2a)$.

Gia tốc hãm $a$ có thể lớn tới đâu? Trên đường bằng, lực ma sát của mặt đường lên lốp là thứ làm xe chậm lại. Lực đó lớn nhất là $\mu m g$, trong đó $\mu$ là hệ số ma sát giữa lốp và mặt đường, $m$ là khối lượng của xe. Vậy $a = \mu g$, và khối lượng triệt tiêu, như trong @eq:braking-distance của M1. Quãng đường dừng là
$$ d = v t_\mathrm{r} + \frac{v^2}{2\mu g} . $$ {#eq:saf-stopping}
Mô hình này coi đường là bằng, thời gian phản ứng là một con số, và gia tốc hãm không đổi cho tới khi xe dừng. Nó cũng coi xe được phanh tốt nhất, tức là khi bánh xe vẫn còn lăn. Bánh xe bị bó cứng thì trượt, mà lốp trượt thì bám đường kém hơn và không lái được. Hệ thống chống bó cứng phanh (ABS) nới phanh của từng bánh khi bánh đó bắt đầu bị bó, nên lốp luôn ở gần độ bám tốt nhất của nó.

Hai phần của quãng đường dừng tăng theo hai cách khác nhau. Quãng đường phản ứng tăng tỉ lệ thuận với tốc độ. Quãng đường phanh tăng theo bình phương tốc độ. Ở tốc độ gấp đôi, xe phanh trong thời gian gấp đôi, với tốc độ trung bình gấp đôi, nên nó cần quãng đường gấp bốn lần. Ở tốc độ thấp, quãng đường phản ứng là phần lớn hơn. Ở tốc độ cao, phần phanh chiếm ưu thế.

## Thời gian phản ứng

Một người bạn thả rơi cây thước giữa hai ngón tay bạn mà không báo trước, và bạn bắt được nó sau khi nó rơi $\qty{20}{cm}$. Một vật rơi không vận tốc đầu qua độ cao $h$ mất thời gian $\sqrt{2h/g}$, nên thời gian phản ứng của bạn là $\qty{0.20}{s}$ (M1, @exr:ruler-drop). Ta có thể đặt $t_\mathrm{r} = \qty{0.2}{s}$ vào @eq:saf-stopping không? Không. Trong phép thử với cây thước, bạn biết điều gì sẽ xảy ra và phải làm gì, và các ngón tay đã ở sẵn chỗ. Trên đường, trước hết bạn phải nhận ra có điều gì không ổn và thấy đó là gì. Sau đó bạn mới quyết định phanh và chuyển chân từ bàn đạp này sang bàn đạp kia.

Các nghiên cứu về người lái xe đo thời gian từ lúc nguy hiểm xuất hiện tới lúc chân chạm phanh. Marc Green đã tổng hợp các nghiên cứu đó vào năm 2000 [@green2000]. Người lái hoàn toàn chờ sẵn tín hiệu, như trong một phép thử trên đường đua, phanh sau 0,70 tới $\qty{0.75}{s}$. Một tín hiệu không được chờ trước nhưng hay gặp, như đèn phanh của xe phía trước, cho khoảng $\qty{1.25}{s}$. Một tình huống bất ngờ thật sự, như một đứa trẻ chạy ra từ sau chiếc xe tải đỗ bên đường, cho khoảng $\qty{1.5}{s}$. Việc chờ sẵn hay không làm thời gian thay đổi khoảng hai lần. @fig:saf-reaction so sánh các thời gian này với phép thử cây thước, và cho quãng đường mà một chiếc xe chạy $\qty{50}{km/h}$ đi được trước khi phanh bắt đầu tác dụng.

::: figure fig:saf-reaction {fig=b1-12-reaction width=0.9}
Các thời gian phản ứng, và quãng đường mà một chiếc xe chạy $\qty{50}{km/h}$ ($\qty{13.9}{m/s}$) đi được trong mỗi thời gian đó trước khi phanh bắt đầu tác dụng. Phép thử cây thước là thời gian của bàn tay khi đã chờ sẵn tín hiệu. Ba thời gian trên đường là thời gian tới lúc phanh trong bài tổng hợp của @green2000. Chúng ứng với người lái chờ sẵn tín hiệu, với đèn phanh phía trước bật sáng, và với tình huống bất ngờ.
:::

Một cây thước rơi mất $\qty{1.5}{s}$ thì phải dài $\tfrac12 g t^2 = \qty{11}{m}$. Trên đường mất thêm hơn một giây, và lí do không phải là cơ bắp chậm. Thời gian thêm ấy dành cho việc nhận ra và quyết định. Trong chương này ta lấy $t_\mathrm{r} = \qty{1.5}{s}$, thời gian cho tình huống bất ngờ, vì nguy hiểm dẫn tới va chạm là nguy hiểm mà không ai chờ trước.

## Đường khô và đường ướt

Hệ số $\mu$ phụ thuộc vào lốp, vào mặt đường và vào lượng nước trên đường. Một sách chuẩn về ô tô cho các giá trị trung bình từ nhiều phép thử [@wong2008]. Trên đường nhựa hay bê tông khô, khi phanh tốt nhất $\mu$ từ 0,8 tới 0,9, và bánh bị bó cứng trượt với $\mu$ bằng 0,75. Trên đường nhựa ướt, khi phanh tốt nhất $\mu$ từ 0,5 tới 0,7, và bánh bị bó cứng có $\mu$ từ 0,45 tới 0,6. Ta lấy $\mu = 0{,}8$ cho đường khô và $\mu = 0{,}5$ cho đường ướt, gần đầu thấp của các khoảng này. Lốp mòn và mặt đường cũ bám kém hơn giá trị trung bình.

::: example ex:saf-fifty (Một đứa trẻ trên đường)
Một chiếc xe chạy $\qty{50}{km/h}$ trên một con phố vào một ngày khô ráo. Một đứa trẻ chạy ra từ sau chiếc xe tải đỗ bên đường. Lấy $t_\mathrm{r} = \qty{1.5}{s}$ và $\mu = 0{,}8$. Tìm quãng đường xe đi được cho tới khi dừng, trên đường khô và trên đường ướt với $\mu = 0{,}5$.

*Ước lượng.* Tốc độ khoảng $\qty{14}{m/s}$, nên xe đi được khoảng $\qty{21}{m}$ trước khi phanh tác dụng. Gia tốc hãm khoảng $\qty{8}{m/s^2}$, nên quãng đường phanh là $14^2/16 \approx \qty{12}{m}$. Xe dừng sau khoảng $\qty{33}{m}$.

*Lời giải.* Tốc độ là $\qty{50}{km/h} = \qty{13.89}{m/s}$. Quãng đường phản ứng là $\qty{13.89}{m/s} \times \qty{1.5}{s} = \qty{20.8}{m}$. Trên đường khô, gia tốc hãm là $0{,}8 \times \const{g_n} = \qty{7.85}{m/s^2}$, nên
$$ \frac{v^2}{2\mu g} = \frac{(\qty{13.89}{m/s})^2}{2 \times \qty{7.85}{m/s^2}} = \qty{12.3}{m} , $$
và @eq:saf-stopping cho $d = \qty{20.8}{m} + \qty{12.3}{m} = \qty{33.1}{m}$. Trên đường ướt, gia tốc hãm là $\qty{4.90}{m/s^2}$, quãng đường phanh là $\qty{19.7}{m}$, và $d = \qty{40.5}{m}$.

*Kiểm tra.* Trên đường ướt quãng đường phanh tăng $0{,}8/0{,}5 = 1{,}6$ lần, đúng như phải thế, và $12{,}3 \times 1{,}6 = 19{,}7$. Quãng đường phản ứng không đổi: nước trên đường không làm người lái chậm đi. Trên đường khô, hơn một nửa quãng đường dừng diễn ra trước khi phanh làm được gì.
:::

@fig:saf-road vẽ hai phần của quãng đường dừng trên cùng một con đường, ở ba tốc độ, khi đường khô và khi đường ướt. @fig:saf-stop-speed vẽ quãng đường dừng theo tốc độ. Ở $\qty{30}{km/h}$ trên đường khô xe dừng sau $\qty{16.9}{m}$, ở $\qty{70}{km/h}$ sau $\qty{53.3}{m}$. Tốc độ tăng 2,3 lần, còn quãng đường dừng tăng 3,2 lần. Trên đường ướt ở $\qty{70}{km/h}$, quãng đường dừng là $\qty{67.7}{m}$.

::: figure fig:saf-road {fig=b1-12-road width=1}
Quãng đường dừng trên cùng một con đường, vẽ đúng tỉ lệ, cho một chiếc xe chạy $\qty{30}{km/h}$, $\qty{50}{km/h}$ và $\qty{70}{km/h}$, theo @eq:saf-stopping với $t_\mathrm{r} = \qty{1.5}{s}$. Mỗi thanh gồm quãng đường phản ứng (màu xám) rồi tới quãng đường phanh (tô đậm), cho đường khô với $\mu = 0{,}8$ và đường ướt với $\mu = 0{,}5$ [@wong2008].
:::

::: figure fig:saf-stop-speed {fig=b1-12-stop-speed width=0.9 interactive=saf-stopping}
Quãng đường dừng theo tốc độ, tính bằng @eq:saf-stopping với $t_\mathrm{r} = \qty{1.5}{s}$, trên đường khô ($\mu = 0{,}8$) và đường ướt ($\mu = 0{,}5$). Đường thẳng nét đứt là riêng quãng đường phản ứng. Khoảng cách giữa nó và mỗi đường cong là quãng đường phanh, tăng theo bình phương tốc độ.
:::

Bộ luật Đường bộ của Anh (Highway Code) yêu cầu người lái giữ quãng đường ít nhất gấp đôi quãng đường dừng trên đường khô khi đường ướt [@dft-highway-code-weather]. Mô hình của ta chỉ cho 1,2 tới 1,3 lần, vì phần phản ứng không đổi. Bộ luật tính cho những trường hợp xấu hơn của ta: lốp mòn, nước đọng trên đường, và người lái phanh muộn. Một mô hình cho quãng đường ngắn nhất mà vật lí cho phép, chứ không phải quãng đường nên dành ra khi lái xe.

## Phần tốc độ còn lại

Bây giờ trở lại câu dự đoán ở đầu chương. Hai chiếc xe chạy song song, một chiếc với tốc độ $v_1 = \qty{50}{km/h}$ và một chiếc với tốc độ $v_2 = \qty{60}{km/h}$. Một đứa trẻ bước ra ở chỗ mà chiếc xe thứ nhất vừa kịp dừng cách em một bước chân, ở khoảng cách $D$ phía trước. Hai người lái phản ứng trong cùng một thời gian và phanh mạnh như nhau. Chiếc xe thứ hai tới chỗ đứa trẻ với tốc độ bao nhiêu?

::: derivation der:saf-impact (Tốc độ tại chướng ngại vật)
Chướng ngại vật ở đúng quãng đường dừng của chiếc xe thứ nhất, $D = v_1 t_\mathrm{r} + v_1^2/(2a)$. Trong lúc người lái phản ứng, chiếc xe thứ hai đi được $v_2 t_\mathrm{r}$. Sau đó nó phanh trên phần đường còn lại, $D - v_2 t_\mathrm{r}$, nếu phần này dương. Trong lúc phanh, $v^2$ giảm $2a$ sau mỗi mét, theo @eq:const-a-speed. Vậy nó tới chướng ngại vật với tốc độ $v_\mathrm{i}$, trong đó
$$ v_\mathrm{i}^2 = v_2^2 - 2a\,(D - v_2 t_\mathrm{r}) . $$ {#eq:saf-impact}
Nếu $v_\mathrm{i}^2$ tính ra âm thì chiếc xe thứ hai cũng dừng kịp.
:::

::: example ex:saf-sixty (Thêm mười kilômét trên giờ)
Lấy con đường khô của @ex:saf-fifty, với $D = \qty{33.1}{m}$. Tìm tốc độ mà chiếc xe chạy $\qty{60}{km/h}$ va vào đứa trẻ.

*Ước lượng.* Chiếc xe nhanh hơn đi được khoảng $\qty{25}{m}$ trước khi người lái phanh, nên nó chỉ còn khoảng $\qty{8}{m}$ để phanh. Với gia tốc hãm $\qty{8}{m/s^2}$, quãng đó lấy đi khoảng $2 \times 8 \times 8 = \qty{128}{m^2/s^2}$ khỏi $v^2 \approx \qty{280}{m^2/s^2}$. Còn lại khoảng một nửa $v^2$, nên tốc độ là khoảng $0{,}7 \times \qty{60}{km/h} \approx \qty{42}{km/h}$.

*Lời giải.* Tốc độ là $v_2 = \qty{16.67}{m/s}$. Trong lúc người lái phản ứng, xe đi được $\qty{16.67}{m/s} \times \qty{1.5}{s} = \qty{25.0}{m}$, và còn lại $D - v_2 t_\mathrm{r} = \qty{8.1}{m}$. @eq:saf-impact cho
$$ v_\mathrm{i}^2 = (\qty{16.67}{m/s})^2 - 2 \times \qty{7.85}{m/s^2} \times \qty{8.1}{m} = \qty{150}{m^2/s^2} , $$
nên $v_\mathrm{i} = \qty{12.3}{m/s} = \qty{44}{km/h}$.

*Kiểm tra.* Một vật rơi không vận tốc đầu đạt tốc độ $\qty{12.3}{m/s}$ sau khi rơi $v^2/(2g) = \qty{7.7}{m}$, bằng chiều cao của hai, ba tầng nhà. Tốc độ ban đầu chỉ cao hơn $\qty{10}{km/h}$ đã biến một lần dừng kịp thành cú va mạnh như thế. Trên đường ướt, với $D = \qty{40.5}{m}$, cũng chiếc xe ấy va vào với tốc độ $\qty{40}{km/h}$.
:::

@fig:saf-impact cho thấy vì sao còn lại nhiều tốc độ đến thế. Xe đang phanh mất $v^2$ đều đặn sau mỗi mét, chứ không phải mất $v$ đều đặn. Vì vậy lúc đầu tốc độ giảm chậm, về cuối mới giảm nhanh. Trong $\qty{8}{m}$ phanh đầu tiên, chiếc xe chạy $\qty{60}{km/h}$ chỉ mất $\qty{16}{km/h}$. Chiếc xe chạy $\qty{50}{km/h}$ dùng $\qty{8}{m}$ cuối cùng của nó để mất nốt khoảng $\qty{40}{km/h}$ cuối cùng. Ở chỗ chiếc xe chậm hơn đã dừng, chiếc xe nhanh hơn vẫn còn gần ba phần tư tốc độ của nó. Đó là lí do các thành phố đặt giới hạn tốc độ $\qty{30}{km/h}$ hay $\qty{50}{km/h}$ gần trường học. Đó cũng là lí do chạy quá giới hạn vài kilômét trên giờ đã là đáng kể.

::: figure fig:saf-impact {fig=b1-12-impact width=0.9}
Tốc độ của hai chiếc xe theo khoảng cách tính từ chỗ người lái nhìn thấy đứa trẻ, trên đường khô với $t_\mathrm{r} = \qty{1.5}{s}$ và $\mu = 0{,}8$. Chiếc xe chạy $\qty{50}{km/h}$ dừng ở $\qty{33.1}{m}$. Chiếc xe chạy $\qty{60}{km/h}$ tới đó vẫn còn đang phanh, và va vào với tốc độ $\qty{44}{km/h}$.
:::

Không có gì trong @eq:saf-stopping phụ thuộc vào khối lượng. Một chiếc xe máy chạy $\qty{50}{km/h}$ dưới trời mưa cũng cần $\qty{40.5}{m}$ như ô tô, nếu người lái phanh mạnh như vậy. Nhiều người đi xe máy phanh nhẹ hơn trên đường ướt, vì sợ bánh xe trượt. Và người đi xe máy khi va chạm không có vùng biến dạng cũng không có dây an toàn. @sec:saf-crumple-zones cho thấy những thứ đó làm gì cho người ngồi trong ô tô, và @sec:saf-helmets cho thấy mũ bảo hiểm làm gì cho người đi xe máy.

::: check chk:saf-stopping
1. Tìm quãng đường dừng của một chiếc xe chạy $\qty{30}{km/h}$ trên đường ướt, với $t_\mathrm{r} = \qty{1.5}{s}$ và $\mu = 0{,}5$.
2. Một người lái chờ sẵn đèn tín hiệu đổi màu phanh sau $\qty{0.7}{s}$. Điều đó làm quãng đường dừng của @ex:saf-fifty trên đường khô ngắn đi bao nhiêu?
3. Dùng @eq:saf-impact để chứng tỏ rằng một chiếc xe chạy $\qty{55}{km/h}$ va vào đứa trẻ của @ex:saf-sixty với tốc độ khoảng $\qty{31}{km/h}$.
:::
