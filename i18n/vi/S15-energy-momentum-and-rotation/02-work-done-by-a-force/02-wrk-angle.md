---
title: Công khi lực xiên góc
source: content/S15-energy-momentum-and-rotation/02-work-done-by-a-force/02-wrk-angle.md
source_hash: "87319839"
translator: agent
reviewed_by: ""
---

Sợi dây kéo xe trượt tuyết ở @ex:fan-sledge chếch lên \qty{30}{°} so với mặt tuyết, còn xe trượt đi dọc theo mặt tuyết. Lực kéo và chuyển động không cùng phương, cũng không vuông góc với nhau. @sec:wrk-force-and-distance chỉ cho công trong hai trường hợp ấy. Bao nhiêu phần lực kéo thực hiện công?

## Thành phần dọc theo chuyển động

Tách lực thành hai thành phần như ở @sec:fan-components, @fig:wrk-angle. Thành phần thứ nhất dọc theo độ dịch chuyển, thành phần kia vuông góc với độ dịch chuyển. Gọi $\theta$ là góc giữa lực và độ dịch chuyển. Thành phần dọc theo độ dịch chuyển là $F\cos\theta$, và thành phần này thực hiện công như ở @eq:wrk-along. Thành phần vuông góc với độ dịch chuyển không thực hiện công, như lực đẩy của người khuân vác trên sân ga đã cho thấy. Vậy công của lực là
$$ W = F d\cos\theta . $$ {#eq:wrk-angle}

Quy tắc này đúng với lực không đổi về độ lớn và hướng, khi điểm đặt lực dịch chuyển trên đường thẳng. Góc $\theta$ đo giữa lực và độ dịch chuyển, không đo từ phương ngang. Với xe trượt tuyết trên mặt tuyết phẳng, hai góc này bằng nhau, nhưng trên mặt dốc thì chúng khác nhau.

::: figure fig:wrk-angle {fig=s15-02-angle width=0.9 interactive=wrk-angle}
Lực $F$ kéo cái hộp theo góc $\theta$ so với độ dịch chuyển $d$ của hộp. Các mũi tên nét đứt là thành phần của lực dọc theo độ dịch chuyển, $F\cos\theta$, và thành phần vuông góc với độ dịch chuyển. Chỉ thành phần dọc theo độ dịch chuyển thực hiện công.
:::

Trong hình động của @fig:wrk-angle, một thanh trượt xoay lực kéo từ \qty{0}{°} đến \qty{180}{°}, thanh trượt kia đặt độ lớn của lực. Thành phần dọc theo chuyển động và công thay đổi theo. Công giảm về không ở \qty{90}{°} và trở thành âm khi góc lớn hơn.

@eq:wrk-angle còn có cách đọc thứ hai, nếu bạn nhóm lại thành $W = F\,(d\cos\theta)$. Khi đó $d\cos\theta$ là thành phần của độ dịch chuyển dọc theo lực. Vậy công cũng bằng lực nhân quãng đường đi được dọc theo lực. Hai cách đọc luôn cho cùng một số, nên hãy chọn cách làm phép tính dễ hơn.

::: example ex:wrk-stairs (Người khuân vác trên cầu thang)
Người khuân vác ở @fig:wrk-opening xách túi \qty{15}{kg} leo cầu thang, đi đều bước. Cầu thang cao \qty{6.0}{m} trên chiều ngang \qty{9.0}{m}, @fig:wrk-stairs. Tìm công của lực đẩy của anh lên túi.

Dữ kiện: $m = \qty{15}{kg}$; độ cao \qty{6.0}{m}; chiều ngang \qty{9.0}{m}; $g = \const{g}$.

Ước lượng: lực đẩy khoảng \qty{150}{N} hướng lên, và túi lên cao \qty{6}{m}, nên công khoảng \qty{900}{J}.

*Lực.* Túi chuyển động với tốc độ không đổi, nên lực đẩy của bàn tay bằng trọng lượng, hướng thẳng lên:
$$ F = m g = \qty{147.15}{N} . $$

*Độ dịch chuyển.* Theo định lí Pythagoras, túi dịch chuyển
$$ d = \sqrt{(\qty{9.0}{m})^2 + (\qty{6.0}{m})^2} = \qty{10.817}{m} . $$
Góc giữa lực đẩy thẳng đứng và độ dịch chuyển xiên có tang bằng $9{,}0 / 6{,}0$, nên $\theta = \qty{56.31}{°}$.

*Công.* Theo @eq:wrk-angle,
$$ W = F d\cos\theta = \qty{147.15}{N} \times \qty{10.817}{m} \times \cos\qty{56.31}{°} = \qty{882.9}{J} \approx \qty{883}{J} . $$

Đơn vị: $\cos\theta$ không có đơn vị, nên công tính bằng niutơn mét, tức là jun.

Kiểm tra: cách đọc thứ hai ngắn hơn. Thành phần của độ dịch chuyển dọc theo lực đẩy là $d\cos\theta = \qty{6.0}{m}$, tức độ cao của cầu thang. Vậy $W = \qty{147.15}{N} \times \qty{6.0}{m} = \qty{882.9}{J}$, đúng số trên. Trên sân ga nằm ngang, người khuân vác không thực hiện công lên túi, còn trên cầu thang anh thực hiện \qty{883}{J}.
:::

::: figure fig:wrk-stairs {fig=s15-02-stairs width=0.9}
Túi của @ex:wrk-stairs được xách lên cầu thang. Mũi tên đặc là lực đẩy hướng lên tác dụng lên túi. Mũi tên rỗng là độ dịch chuyển của túi, hợp với lực đẩy góc $\theta$. Đường nét đứt đánh dấu thành phần của độ dịch chuyển dọc theo lực đẩy: độ cao \qty{6.0}{m}.
:::

## Công dương, công bằng không và công âm

Côsin của góc nằm giữa \qty{0}{°} và \qty{90}{°} là số dương, còn ở \qty{90}{°} côsin bằng không. Quá \qty{90}{°}, tới \qty{180}{°}, máy tính đặt ở chế độ độ cho côsin âm: $\cos\qty{120}{°} = -0{,}5$ và $\cos\qty{180}{°} = -1$ (math3:S19, Chương 5). Vậy @eq:wrk-angle cho ba loại công, @fig:wrk-signs.

- Với $\theta$ nhỏ hơn \qty{90}{°}, công dương. Lực giúp chuyển động, như lực kéo xe trượt tuyết.
- Với $\theta = \qty{90}{°}$, công bằng không. Lực vuông góc với chuyển động, như lực đẩy của người khuân vác trên sân ga.
- Với $\theta$ lớn hơn \qty{90}{°}, lực thực hiện **công âm**. Lực chống lại chuyển động, như bàn tay làm quả bóng đang lăn chậm lại.

::: figure fig:wrk-signs {fig=s15-02-signs width=1}
Dấu của công. Trong mỗi phần, mũi tên rỗng là độ dịch chuyển của cái hộp, còn mũi tên đặc là lực tác dụng lên hộp. (a) Lực hợp với độ dịch chuyển góc \qty{30}{°}: công dương. (b) Lực ở góc \qty{90}{°}: công bằng không. (c) Lực ở góc \qty{150}{°}: công âm.
:::

Dấu của công có nghĩa gì? Dấu cho biết lực giúp chuyển động hay chống lại chuyển động, chứ không chỉ hướng nào trong không gian. Công hoàn toàn không có hướng. Công là số có dấu, giống nhiệt độ, chứ không phải vectơ như lực. Vì vậy hai công cộng với nhau như hai số thông thường, kèm theo dấu.

## Phản lực pháp tuyến và lực ma sát trên sàn nằm ngang

Cái hộp trượt trên sàn nằm ngang, và sàn tác dụng lên hộp hai lực. Lực nào thực hiện công lên hộp? Phản lực pháp tuyến hướng thẳng lên, hợp với độ dịch chuyển góc \qty{90}{°}. Vậy phản lực pháp tuyến của sàn nằm ngang không thực hiện công lên hộp. Trọng lượng hướng thẳng xuống, cũng hợp với độ dịch chuyển góc \qty{90}{°}, nên cũng không thực hiện công.

Lực ma sát trượt hướng dọc theo sàn, ngược với chuyển động của hộp (@sec:frc-friction). Lực này hợp với độ dịch chuyển góc \qty{180}{°}, và $\cos\qty{180}{°} = -1$. Vậy công của lực ma sát trượt lên hộp là
$$ W_f = -F_{f,k}\,d . $$ {#eq:wrk-friction}

Quy tắc này đúng với vật trượt trên sàn đứng yên, với $d$ là quãng đường vật trượt. Khi đó công của lực ma sát lên vật luôn âm.

::: example ex:wrk-slide (Cái hộp trượt tới khi dừng)
Cái hộp \qty{5.0}{kg} bị đẩy mạnh, rồi trượt \qty{2.4}{m} trên sàn nằm ngang trước khi dừng lại, @fig:wrk-ex-slide. Hệ số ma sát trượt là $\mu_k = 0{,}30$. Tìm công của lực ma sát lên hộp trong khi hộp trượt.

Dữ kiện: $m = \qty{5.0}{kg}$; $d = \qty{2.4}{m}$; $\mu_k = 0{,}30$; $g = \const{g}$.

Ước lượng: trọng lượng khoảng \qty{50}{N}, nên lực ma sát khoảng \qty{15}{N}, và công khoảng $-\qty{15}{N} \times \qty{2.4}{m} = -\qty{36}{J}$.

*Lực ma sát.* Trên sàn nằm ngang, khi không có lực nào khác vuông góc với sàn, phản lực pháp tuyến bằng trọng lượng, $F_N = m g = \qty{49.05}{N}$. Theo @eq:frc-kinetic,
$$ F_{f,k} = \mu_k F_N = 0.30 \times \qty{49.05}{N} = \qty{14.715}{N} . $$

*Công.* Theo @eq:wrk-friction,
$$ W_f = -F_{f,k}\,d = -\qty{14.715}{N} \times \qty{2.4}{m} = -\qty{35.316}{J} \approx -\qty{35.3}{J} . $$

Đơn vị: niutơn nhân mét cho jun.

Kiểm tra: kết quả gần với ước lượng, và dấu âm vì lực ma sát chống lại chuyển động. Cú đẩy trước khi hộp trượt không được tính ở đây, vì câu hỏi chỉ hỏi về lúc hộp trượt.
:::

::: figure fig:wrk-ex-slide {fig=s15-02-ex-slide width=0.9}
Cái hộp của @ex:wrk-slide trượt tới khi dừng. Mũi tên rỗng là độ dịch chuyển \qty{2.4}{m} của hộp, còn mũi tên đặc là lực ma sát trượt, hướng ngược lại.
:::

## Xe trượt tuyết ở Chương 1

Xe trượt tuyết ở @ex:fan-sledge chịu bốn lực, và mỗi lực thực hiện công riêng. Xem xe trượt tuyết và em bé như một vật, được kéo đi \qty{50}{m} trên mặt tuyết phẳng, @fig:wrk-sledge-fbd.

::: example ex:wrk-sledge (Công của từng lực tác dụng lên xe trượt tuyết)
Xe trượt tuyết và em bé có khối lượng \qty{25}{kg}. Sợi dây kéo với lực \qty{120}{N}, chếch lên \qty{30}{°} so với mặt tuyết, và $\mu_k = 0{,}10$. Tìm công của từng lực tác dụng lên xe trượt tuyết khi xe đi được \qty{50}{m}.

Dữ kiện: $m = \qty{25}{kg}$; $F_T = \qty{120}{N}$; $\theta = \qty{30}{°}$; $\mu_k = 0{,}10$; $d = \qty{50}{m}$; $g = \const{g}$.

Ước lượng: phần lớn lực kéo hướng về phía trước, khoảng \qty{100}{N}, nên sợi dây thực hiện công khoảng \qty{5000}{J}. Lực ma sát khoảng \qty{20}{N}, nên công của lực ma sát khoảng $-\qty{1000}{J}$.

*Các lực.* @ex:fan-sledge đã tìm được các lực: $F_g = \qty{245.25}{N}$, $F_N = \qty{185.25}{N}$ và $F_{f,k} = \qty{18.525}{N}$.

*Các công.* Mỗi lực hợp với độ dịch chuyển góc riêng, và @eq:wrk-angle cho công của lực đó.

| Lực | Độ lớn (N) | Góc với $d$ | Công (J) |
| --- | --- | --- | --- |
| lực căng $F_T$ | 120 | \qty{30}{°} | $+5196{,}15$ |
| lực ma sát trượt $F_{f,k}$ | 18,525 | \qty{180}{°} | $-926{,}25$ |
| trọng lượng $F_g$ | 245,25 | \qty{90}{°} | 0 |
| phản lực pháp tuyến $F_N$ | 185,25 | \qty{90}{°} | 0 |

Vậy sợi dây thực hiện công khoảng \qty{5.20}{kJ} lên xe trượt tuyết, còn lực ma sát thực hiện khoảng $-\qty{926}{J}$. Trọng lượng và phản lực pháp tuyến không thực hiện công.

Đơn vị: mỗi công là niutơn nhân mét, tính bằng jun; \qty{1}{kJ} bằng \qty{1000}{J}.

Kiểm tra: công của sợi dây là $\qty{120}{N} \times \qty{50}{m} \times 0{,}866 = \qty{5196}{J}$. Công này nhỏ hơn \qty{6000}{J} của sợi dây kéo nằm ngang dọc theo mặt tuyết, đúng như mong đợi.
:::

::: figure fig:wrk-sledge-fbd {fig=s15-02-sledge-fbd width=1}
(a) Xe trượt tuyết của @ex:wrk-sledge được kéo đi \qty{50}{m} trên mặt tuyết phẳng bằng sợi dây nghiêng \qty{30}{°}. (b) Giản đồ lực của xe, các lực vẽ theo tỉ lệ, và độ dịch chuyển là mũi tên rỗng. Hãy nhìn góc mà mỗi lực hợp với độ dịch chuyển.
:::

Sợi dây kéo lên trên và cả về phía trước, nhưng xe trượt tuyết không đi lên. Vậy thành phần hướng lên của lực kéo không thực hiện công lên xe. Thành phần này vẫn quan trọng, vì nó làm giảm phản lực pháp tuyến và do đó giảm lực ma sát (@sec:fan-pulling-at-an-angle).

::: check chk:wrk-angle
1. Sợi dây kéo thùng hàng đi \qty{20}{m} trên sàn nằm ngang với lực \qty{60}{N}, chếch lên \qty{40}{°} so với sàn. Tìm công của lực kéo.
2. Lực thực hiện công bằng không lên vật đang chuyển động. Góc giữa lực và độ dịch chuyển bằng bao nhiêu?
3. Tìm công của lực \qty{30}{N} lên vật dịch chuyển \qty{4.0}{m} theo hướng hợp với lực góc \qty{120}{°}.
4. Công có phải là vectơ không? Nêu lí do.
5. Đĩa khúc côn cầu \qty{0.17}{kg} trượt \qty{12}{m} trên mặt băng với $\mu_k = 0{,}05$. Tìm công của lực ma sát lên đĩa.
:::
