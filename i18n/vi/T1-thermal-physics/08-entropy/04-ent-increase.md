---
title: "Entropy luôn tăng"
source: content/T1-thermal-physics/08-entropy/04-ent-increase.md
source_hash: "958c1e3b"
translator: agent
reviewed_by: ""
---

Một người bạn cho bạn xem hai đoạn phim ngắn trên điện thoại và nói rằng đoạn nào cũng có thể đang chạy ngược. Ở đoạn thứ nhất, một ngọn đèn đung đưa nhẹ trên sợi dây dài. Ở đoạn thứ hai, một viên nước đá lớn dần lên trong cốc nước. Đoạn thứ nhất thì bạn chịu, vì ngọn đèn đung đưa chiều nào cũng như nhau. Đoạn thứ hai thì bạn nhìn là biết ngay. Mục này gắn một con số cho điều bạn vừa nhận ra (@fig:ent-film).

::: figure fig:ent-film {fig=t1-08-film width=1}
Bốn khung hình của cốc nước ở @fig:ent-opening, được khuấy đều suốt thời gian đó. Con số trong nước là nhiệt độ của nó. Dưới mỗi khung là phần entropy mà nước đá và nước đã được thêm, tính chung từ lúc đầu. Phần ấy tăng dần từ trái sang phải. Đoạn phim nào có phần ấy giảm là phim đang chạy ngược.
:::

## Quy tắc cho quá trình thật

Tới giờ ta đã tính độ biến thiên entropy cho chiếc chảo, cho nước đá và cho nước pha, và lần nào tổng cũng tăng. Bất đẳng thức Clausius cho thấy đó không phải là tình cờ.

::: derivation der:ent-increase (Entropy trong một quá trình thật)
Cho hệ đi từ A đến B theo một quá trình thật, dữ dội đến đâu cũng được. Trên đường đi, nó nhận mỗi nhiệt lượng nhỏ $\delta Q$ từ một vật ở nhiệt độ $T$. Bây giờ đưa nó từ B về A theo một đường thuận nghịch. Hai chặng gộp lại là một chu trình, nên @eq:ent-clausius cho:
$$ \int_\mathrm{A}^\mathrm{B} \frac{\delta Q}{T} + \int_\mathrm{B}^\mathrm{A} \frac{\delta Q_\mathrm{rev}}{T} \le 0 . $$
Theo @eq:ent-change, tích phân thứ hai là $S_\mathrm{A} - S_\mathrm{B}$. Vậy
$$ S_\mathrm{B} - S_\mathrm{A} \ge \int_\mathrm{A}^\mathrm{B} \frac{\delta Q}{T} , $$ {#eq:ent-real}
và dấu bằng ứng với quá trình thuận nghịch.
:::

Như vậy, nhiệt lượng chia cho nhiệt độ mà vật nhận vào là mức tăng ít nhất của entropy của nó. Trong một quá trình thật, lúc nào cũng có thêm một phần nữa. Khí ùa vào bình rỗng là trường hợp cực đoan. Nó không nhận nhiệt, nên vế phải bằng không, và cả \qty{5.76}{J/K} đều là phần thêm.

Hãy chặn hẳn đường của nhiệt. Khi đó vế phải của @eq:ent-real bằng không với mọi quá trình.

::: law law:ent-increase (Nguyên lí tăng entropy) {evidence=lab:ent-ice-fusion}
Entropy của một hệ không trao đổi nhiệt không bao giờ giảm. Nó giữ nguyên trong quá trình thuận nghịch và tăng trong mọi quá trình khác:
$$ \Delta S \ge 0 . $$ {#eq:ent-increase}
Hệ có thể sinh công hoặc nhận công. Đây là **nguyên lí tăng entropy**.
:::

Phần lớn các hệ có trao đổi nhiệt với bên ngoài. Khi ấy hãy vẽ đường ranh rộng ra, cho tới khi nó bao hết mọi vật tham gia. Không có nhiệt nào đi qua đường ranh rộng này, và nguyên lí đúng cho toàn bộ. Với một hệ và môi trường xung quanh nó, ta viết
$$ S_\mathrm{made} = \Delta S_\text{hệ} + \Delta S_\text{xung quanh} \ge 0 , $$ {#eq:ent-made}
và gọi $S_\mathrm{made}$ là entropy sinh ra. Năng lượng chỉ chuyển từ vật này sang vật khác. Entropy cũng chuyển đi, nhưng có một phần là mới, và phần đã sinh ra thì không cách nào xoá khỏi thế giới này được nữa. @fig:ent-free-expansion tính như thế cho hai cách làm thể tích khí tăng gấp đôi.

::: figure fig:ent-free-expansion {fig=t1-08-free-expansion width=1 interactive=ent-free-expansion}
Bảng tính cho một mol khí tăng thể tích gấp đôi ở \qty{300}{K}, theo hai cách ở @fig:ent-predict. (a) Từ từ, đẩy pit-tông: bể nước mất đúng phần khí được thêm, và không có entropy nào sinh ra. (b) Qua van: bên ngoài không có gì thay đổi, và cả \qty{5.76}{J/K} đều là entropy sinh ra.
:::

Nguyên lí không nói rằng vật nào cũng được thêm entropy. Tách cà phê nguội đi thì mất entropy, nước đông lại cũng vậy. Nguyên lí nói rằng một vật khác phải được thêm ít nhất chừng ấy, và để có điều đó, có khi ta phải tốn công.

::: example ex:ent-ice-tray (Giá của một khay nước đá)
Ngăn đá của tủ lạnh biến \qty{0.50}{kg} nước ở \qty{0}{°C} thành nước đá ở \qty{0}{°C}, trong một gian bếp ở \qty{20}{°C}. Entropy của nước giảm bao nhiêu? Gian bếp phải nhận ít nhất bao nhiêu nhiệt lượng, và tủ lạnh cần ít nhất bao nhiêu công?

*Giải.* Nước nhả $mL = 0{,}50 \times 334 = \qty{167}{kJ}$ ở \qty{273.15}{K}, nên
$$ \Delta S_\text{nước} = -\frac{\qty{167}{kJ}}{\qty{273.15}{K}} = \qty{-611}{J/K} . $$
Tủ lạnh làm việc theo chu trình và kết thúc đúng như lúc đầu. Vậy gian bếp phải được thêm ít nhất \qty{611}{J/K}, ở \qty{293.15}{K}. Muốn thế, nó phải nhận ít nhất $611{,}4 \times 293{,}15 = \qty{179.2}{kJ}$. Nguyên lí thứ nhất cho công, là hiệu của hai nhiệt lượng: ít nhất \qty{12.2}{kJ}.

*Kiểm tra.* Một tủ lạnh Carnot giữa \qty{273.15}{K} và \qty{293.15}{K} chuyển được $273{,}15/20 = 13{,}7$ jun nhiệt cho mỗi jun công, và $167/13{,}7 = \qty{12.2}{kJ}$. Tủ lạnh thật cần gấp mấy lần như thế. Nó giữ các ngăn lạnh hơn \qty{0}{°C} rất nhiều, và bước nào của nó cũng sinh ra entropy.
:::

## Công bị mất

Entropy sinh ra không chỉ là một con số để đếm. Nó cho biết ta đã có thể thu được bao nhiêu công mà lại bỏ lỡ.

::: derivation der:ent-lost-work (Entropy sinh ra và công bị mất)
Một hệ đi từ A đến B và chỉ trao đổi nhiệt với môi trường xung quanh ở nhiệt độ không đổi $T_0$. Nó nhận nhiệt lượng $Q$ và sinh công $W_\mathrm{out}$. Mọi công của nó đều được tính ở đây, kể cả phần dùng để đẩy không khí ra xa.

1. Theo nguyên lí thứ nhất, $W_\mathrm{out} = Q - \Delta U$.
2. Môi trường mất nhiệt lượng $Q$ ở $T_0$, nên $S_\mathrm{made} = \Delta S - Q/T_0$. Từ đó $Q = T_0\,\Delta S - T_0\,S_\mathrm{made}$.
3. Thay $Q$ vào nguyên lí thứ nhất:
$$ W_\mathrm{out} = \left(T_0\,\Delta S - \Delta U\right) - T_0\,S_\mathrm{made} . $$ {#eq:ent-work-out}

Phần trong ngoặc chỉ phụ thuộc vào hai trạng thái A và B. Vậy công lớn nhất khi không có entropy nào sinh ra, và mọi cách khác đi từ A đến B đều cho ít hơn một lượng
$$ W_\mathrm{lost} = T_0\,S_\mathrm{made} . $$ {#eq:ent-lost-work}
:::

::: lean der:ent-lost-work
Lean kiểm tra phép suy ra này với môi trường xung quanh ở $T_0 > 0$ không đổi. Nó chỉ ra rằng công sinh ra bằng $T_0\,\Delta S - \Delta U$ trừ đi $T_0 S_\mathrm{made}$. Với $S_\mathrm{made} \ge 0$, công lớn nhất khi và chỉ khi không có entropy sinh ra. Nguyên lí thứ nhất và $S_\mathrm{made} \ge 0$ là giả thiết ở đây. Lean cũng kiểm tra @der:ent-increase, với @eq:ent-clausius là giả thiết.
:::

::: example ex:ent-lost-work (Cái giá của một chiếc van mở)
Một mol khí lí tưởng ở \qty{300}{K} tăng thể tích gấp đôi qua một chiếc van, trong căn phòng ở \qty{300}{K}. Bao nhiêu công bị mất? Tính lại cho \qty{1000}{J} nhiệt lượng rò từ một vật ở \qty{400}{K} vào căn phòng ấy.

*Giải.* Khí giãn tự do sinh ra \qty{5.76}{J/K}, nên $W_\mathrm{lost} = 300 \times 5{,}763 = \qty{1729}{J}$. Nhiệt rò sinh ra $1000/300 - 1000/400 = \qty{0.833}{J/K}$, nên ở đó $W_\mathrm{lost} = 300 \times 0{,}8333 = \qty{250}{J}$.

*Kiểm tra.* Cũng khí ấy, nếu đẩy một pit-tông, đã có thể sinh công $nRT\ln 2 = \qty{1729}{J}$. Đó cũng là công ít nhất phải tốn để đẩy khí trở lại, như ở @ex:sdl-undo. Còn với nhiệt rò, một động cơ Carnot giữa \qty{400}{K} và \qty{300}{K} có hiệu suất 0,25, và đã có thể lấy ra \qty{250}{J} từ \qty{1000}{J}. Trong cả hai trường hợp, @eq:ent-lost-work cho đúng công của cỗ máy tốt nhất có thể đặt vào chỗ ấy.
:::

@fig:ent-lost đặt nhiệt rò và động cơ cạnh nhau.

::: figure fig:ent-lost {fig=t1-08-lost width=0.95}
Hai cách dùng \qty{1000}{J} nhiệt lượng từ một vật ở \qty{400}{K}, trong căn phòng ở \qty{300}{K}. (a) Nhiệt rò qua một thanh kim loại. Entropy sinh ra, và không có công nào. (b) Nhiệt chạy một động cơ Carnot. Không có entropy nào sinh ra, và ta thu được \qty{250}{J} công.
:::

Quy tắc này còn dẫn tới một kết quả cũ theo một lối mới. Cốc nước nóng ở @ex:sdl-max-work nguội đi trong phòng và mất \qty{224.1}{J/K}. Căn phòng nhận \qty{73.3}{kJ} của nó ở \qty{293.15}{K}, nên được thêm \qty{249.9}{J/K}. Vậy có \qty{25.8}{J/K} sinh ra, và $293{,}15 \times 25{,}8 = \qty{7.56}{kJ}$ công bị mất. Đó đúng là công mà động cơ tốt nhất đã có thể lấy từ cốc nước, và ta tìm được nó mà không cần động cơ nào, cũng không cần tích phân theo hiệu suất.

Trong mọi trường hợp ấy, không có năng lượng nào mất đi. Cả \qty{1000}{J} của phần nhiệt rò vẫn ở trong phòng. Nhưng ở nhiệt độ của căn phòng thì không động cơ nào còn biến được chúng thành công. Khi người ta nói tiết kiệm năng lượng, thật ra họ muốn nói điều này: giữ năng lượng ở nơi nó còn làm được việc.

Người kĩ sư dùng @eq:ent-lost-work như thám tử dùng bản đồ. Chị đi khắp nhà máy điện, tìm những chỗ sinh ra entropy, rồi nhân với $T_0$. Lò đốt, nơi ngọn lửa ở \qty{2000}{K} đun hơi nước ở \qty{820}{K}, hoá ra là một trong những chỗ tệ nhất, dù ở đó hầu như không có nhiệt nào thoát ra ngoài.

## Thời gian trôi theo chiều nào

Các định luật chuyển động không phân biệt quá khứ với tương lai. Hãy đảo ngược mọi vận tốc của ngọn đèn đung đưa. Đoạn phim chạy ngược khi ấy vẫn tuân theo các định luật Newton, y như đoạn phim đầu. Với từng phân tử của nước và nước đá cũng thế. Vậy mà hai đoạn phim khác nhau, và nguyên lí tăng entropy cho biết khác ở đâu. Trong hai thời điểm của một hệ cô lập, thời điểm nào có nhiều entropy hơn là thời điểm sau. Năm 1928, Arthur Eddington gọi điều này là **mũi tên thời gian** [@eddington1928].

Còn lại một câu đố. Nguyên lí nói rằng từ bây giờ trở đi entropy tăng. Nó sẽ chẳng giúp được gì nếu ngay từ đầu trong cốc chỉ có nước lạnh, không còn chuyện gì để xảy ra. Đoạn phim có chiều vì lúc đầu trong cốc có một viên nước đá. Một điều gì đó đã đặt cốc nước vào trạng thái có entropy thấp.

Hãy lần ngược lại. Viên đá đến từ tủ lạnh, và tủ lạnh đã trả bằng công và làm gian bếp ấm lên. Công ấy đến từ nhà máy điện đốt than, hoặc từ dòng nước mà Mặt Trời đã đưa lên núi. Than cũng vậy: nó là cây cỏ lớn lên dưới ánh nắng từ thuở xa xưa. Mặt Trời toả sáng vì nó nóng hơn khoảng không quanh nó rất nhiều, và nó hình thành từ một đám mây khí trong một vũ trụ còn trẻ. Cứ lùi một bước, tổng entropy lại thấp hơn. Vậy mũi tên cần hai thứ: nguyên lí, và một khởi đầu có rất ít entropy. Vật lí biết rõ điều thứ nhất. Vì sao vũ trụ lại bắt đầu như thế thì vẫn là câu hỏi để ngỏ.

Còn các sinh vật thì sao? Một hạt giống hút không khí và nước, hai chất chẳng có hình thù gì, rồi dựng nên một cái cây. Trật tự của nó tăng lên, và rất có thể entropy của nó nhỏ hơn entropy của những thứ đã tạo thành nó. Nhưng cái cây không bị cô lập. Nó đứng trong một dòng năng lượng chảy qua cả Trái Đất.

Hãy theo dòng ấy ở @fig:ent-earth. Lấy trung bình trên toàn địa cầu, cả ngày lẫn đêm, mỗi mét vuông Trái Đất hấp thụ khoảng \qty{238}{W} ánh nắng. Trái Đất hầu như không nóng lên cũng không nguội đi, nên nó gửi trả vào không gian \qty{238}{W} dưới dạng bức xạ hồng ngoại. Năng lượng đến và đi bằng nhau. Nhưng ánh nắng phát ra từ một bề mặt ở \qty{5772}{K}, còn hồng ngoại rời một hành tinh mà nhìn từ không gian thì giống như một vật ở \qty{255}{K}. Hãy chia cho nhiệt độ, như Clausius đã dạy. Khoảng \qty{0.04}{W/K} đi vào, và \qty{0.94}{W/K} đi ra, gấp hơn hai mươi lần. Phần chênh sinh ra ngay ở đây, bởi gió, sông, cây cối và con người. Chính bạn cũng góp phần khi ngồi đọc sách và sưởi ấm căn phòng với \qty{100}{W}. Sự sống không phá vỡ nguyên lí. Nó sống nhờ dòng chảy này, và làm entropy sinh ra nhanh hơn một chút.

::: figure fig:ent-earth {fig=t1-08-earth width=0.95}
Dòng năng lượng và dòng entropy đi qua một mét vuông Trái Đất, lấy trung bình trên toàn địa cầu. (a) Năng lượng đi ra nhiều bằng năng lượng đi vào. (b) Nhiệt lượng chia cho nhiệt độ ở phần đi ra gấp hơn hai mươi lần ở phần đi vào.
:::

::: check chk:ent-increase
1. Một vật ở \qty{500}{K} truyền \qty{2000}{J} cho một vật ở \qty{250}{K}. Cả hai đều rất lớn. Tìm entropy sinh ra.
2. Môi trường xung quanh ở \qty{300}{K}. Trong câu 1, bao nhiêu công bị mất?
3. Entropy của khí trong một xilanh giảm \qty{3.0}{J/K}. Hãy nêu một cách để điều đó xảy ra, và cho biết bên ngoài phải có chuyện gì.
4. Một chất khí được cách nhiệt kín đi chậm từ A đến B mà không sinh ra entropy. Nó có thể từ B về A khi vẫn cách nhiệt không? Nếu trên đường tới B đã có entropy sinh ra thì sao?
5. Một đoạn phim quay hai quả bi-a chạm nhau rồi rời nhau trên mặt bàn nhẵn. Đoạn thứ hai quay cú khai cuộc, khi một quả bi làm vỡ tam giác mười lăm quả. Với đoạn nào bạn biết được chiều của phim, và vì sao?
:::
