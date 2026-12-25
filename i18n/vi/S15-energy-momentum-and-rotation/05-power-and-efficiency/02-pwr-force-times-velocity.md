---
title: Lực nhân vận tốc
source: content/S15-energy-momentum-and-rotation/05-power-and-efficiency/02-pwr-force-times-velocity.md
source_hash: "a54cf31e"
translator: agent
reviewed_by: ""
---

Quảng cáo đánh giá động cơ ô tô bằng công suất, nhưng trên đường, người lái cảm nhận lực đẩy và nhìn thấy tốc độ. Mục này nối hai điều đó với nhau. Mục cho thấy vì sao cùng một động cơ đẩy mạnh hơn ở tốc độ thấp. Mục cũng cho thấy vì sao công suất gấp đôi không cho tốc độ tối đa gấp đôi.

## Công suất từ lực và tốc độ

::: derivation der:pwr-fv (Công suất từ lực và tốc độ)
Lực không đổi $F$ đẩy vật dọc theo chuyển động, với tốc độ không đổi $v$. Trong thời gian $\Delta t$, vật đi được quãng đường $d = v \Delta t$, và lực thực hiện công $W = F d$, @eq:wrk-along. Theo @eq:pwr-power, công suất của lực là $P = W / \Delta t = F d / \Delta t$, và $d / \Delta t = v$.
:::

Vậy công suất của lực dọc theo chuyển động là
$$ P = F v . $$ {#eq:pwr-fv}
Khi tốc độ thay đổi, $v$ là tốc độ ở một thời điểm, và $P$ là công suất ở thời điểm đó. Khi lực hợp với vận tốc góc $\theta$, chỉ thành phần dọc theo chuyển động thực hiện công, như ở @eq:wrk-angle:
$$ P = F v \cos\theta . $$ {#eq:pwr-angle}
Lực vuông góc với chuyển động có công suất bằng không, chẳng hạn phản lực pháp tuyến lên ô tô trên đường nằm ngang.

Với động cơ cho công suất cố định, @eq:pwr-fv cho biết lực đẩy về phía trước là $F = P / v$. Ở tốc độ thấp, cùng công suất đó cho lực đẩy lớn. Vì sao người lái chuyển về số thấp trên dốc đứng? Số thấp cho phép động cơ phát hết công suất trong khi bánh xe quay chậm. Khi đó ô tô nhận lực đẩy lớn ở tốc độ thấp.

::: example ex:pwr-force (Lực đẩy lên ô tô)
Hệ truyền động của ô tô đưa công suất \qty{50}{kW} tới mặt đường trong khi ô tô tăng tốc qua \qty{25}{m/s}, @fig:pwr-force. Tìm lực đẩy về phía trước của mặt đường lên ô tô. So sánh lực đó với lực cản ở tốc độ này, với $b = \qty{0.40}{kg/m}$ như ở @ex:drg-car.

Dữ kiện: $P = \qty{50}{kW}$; $v = \qty{25}{m/s}$; $b = \qty{0.40}{kg/m}$.

Ước lượng: \qty{50}{kW} là 50 000 jun mỗi giây. Ở \qty{25}{m/s}, đó là 2000 jun cho mỗi mét, nên lực đẩy khoảng 2000 niutơn.

*Lực đẩy.* Từ @eq:pwr-fv,
$$ F = \frac{P}{v} = \frac{\qty{50000}{W}}{\qty{25}{m/s}} = \qty{2000}{N} = \qty{2.0}{kN} . $$

*Lực cản.* Theo @eq:drg-quadratic,
$$ F_D = b v^2 = \qty{0.40}{kg/m} \times (\qty{25}{m/s})^2 = \qty{250}{N} . $$

Đơn vị: $\mathrm{W} / (\mathrm{m/s}) = \mathrm{J/m} = \mathrm{N}$.

Kiểm tra: lực đẩy lớn gấp 8 lần lực cản, nên phần lớn lực đẩy làm ô tô tăng tốc. Ở \qty{5.0}{m/s}, cùng công suất đó cho $\qty{50000}{W} / \qty{5.0}{m/s} = \qty{10000}{N}$: lực đẩy gấp năm lần ở tốc độ bằng một phần năm.
:::

::: figure fig:pwr-force {fig=s15-05-force width=0.75}
Ô tô của @ex:pwr-force, chỉ vẽ các lực dọc theo mặt đường, theo tỉ lệ. Lực đẩy về phía trước lớn hơn nhiều so với lực cản, nên ô tô tăng tốc.
:::

## Tốc độ tối đa của ô tô

Trên đường nằm ngang, ô tô tăng tốc cho tới khi lực cản tăng lên bằng lực đẩy về phía trước. Khi đó ô tô chuyển động với tốc độ tối đa. Bỏ qua lực cản lăn, và gọi $P$ là công suất tới được bánh xe. Ở tốc độ tối đa $F = F_D = b v^2$, @eq:drg-quadratic, nên @eq:pwr-fv cho
$$ P = b v^3 , \qquad v = \left( \frac{P}{b} \right)^{1/3} . $$ {#eq:pwr-topspeed}
Tốc độ tối đa tăng nhanh tới mức nào theo công suất? Tốc độ tối đa chỉ tăng theo căn bậc ba của công suất, @fig:pwr-topspeed. Trong hình động, bạn đặt công suất, và tốc độ tối đa thay đổi theo.

::: figure fig:pwr-topspeed {fig=s15-05-topspeed width=1 interactive=pwr-topspeed}
(a) Ô tô ở tốc độ tối đa trên đường nằm ngang: lực đẩy về phía trước và lực cản cân bằng nhau. (b) Công suất cần cho mỗi tốc độ tối đa, với ô tô của @ex:pwr-topspeed. Hãy dõi theo đường cong: công suất gấp đôi chỉ dời tốc độ tối đa sang phải một chút.
:::

::: example ex:pwr-topspeed (Công suất gấp đôi)
Ô tô có $b = \qty{0.40}{kg/m}$, như ở @ex:drg-car, và động cơ cho \qty{50}{kW} ở bánh xe. Tìm tốc độ tối đa của ô tô trên đường nằm ngang. Rồi tìm tốc độ tối đa của ô tô cùng hình dạng có công suất gấp đôi.

Dữ kiện: $b = \qty{0.40}{kg/m}$; $P = \qty{50}{kW}$, rồi $2P = \qty{100}{kW}$.

Ước lượng: $P / b = 125\,000$ trong đơn vị SI, và $50^3 = 125\,000$, nên tốc độ tối đa gần \qty{50}{m/s}.

*Ô tô thứ nhất.* Theo @eq:pwr-topspeed,
$$ v = \left( \frac{\qty{50000}{W}}{\qty{0.40}{kg/m}} \right)^{1/3} = \qty{50.0}{m/s} , $$
tức \qty{180}{km/h}.

*Công suất gấp đôi.*
$$ v = \left( \frac{\qty{100000}{W}}{\qty{0.40}{kg/m}} \right)^{1/3} = \qty{63.0}{m/s} , $$
khoảng \qty{227}{km/h}. Tỉ số là $63{,}0 / 50{,}0 = 1{,}26$, đúng bằng $2^{1/3}$.

Đơn vị: $\mathrm{W} / (\mathrm{kg/m}) = \mathrm{m^3/s^3}$, có căn bậc ba là $\mathrm{m/s}$.

Kiểm tra: công suất bằng không cho tốc độ tối đa bằng không. Muốn tốc độ tối đa gấp đôi, ô tô cần công suất gấp $2^3 = 8$ lần.
:::

Vậy đáp án cho phần Dự đoán ở đầu chương là không. Công suất gấp đôi chỉ làm tốc độ tối đa tăng thêm 26 phần trăm. Lí do là lực cản tăng theo $v^2$, còn công suất tăng theo $v^3$. Với cùng $b$, động cơ \qty{110}{kW} trong quảng cáo sẽ cho $(\qty{110000}{W} / \qty{0.40}{kg/m})^{1/3} = \qty{65.0}{m/s}$, khoảng \qty{234}{km/h}. Ô tô thật có động cơ đó chạy chậm hơn, vì hệ truyền động và lực cản lăn lấy đi một phần công suất.

## Công suất của tên lửa

Tầng thứ nhất của tên lửa Saturn V đưa Apollo 11 lên vũ trụ có năm động cơ F-1. Lực đẩy của chúng, quy về không khí ở mực nước biển, cộng lại bằng \qty{33.6}{MN} [@msfc1969, Table 5-1]. Lúc rời bệ, tên lửa đứng yên trên bệ phóng, và công suất của lực đẩy bằng không. Ở \qty{135.2}{s}, báo cáo chuyến bay cho tốc độ \qty{1979.0}{m/s} [@msfc1969, Table 4-2]. Coi lực đẩy hướng dọc theo vận tốc. Khi đó @eq:pwr-fv cho
$$ P = F v = \qty{33.6}{MN} \times \qty{1979.0}{m/s} = \qty{66.5}{GW} . $$
Lúc đó động cơ giữa tắt. Bốn động cơ ngoài cho \qty{26.9}{MN}, nên công suất giảm xuống $\qty{26.9}{MN} \times \qty{1979.0}{m/s} = \qty{53.2}{GW}$. Các động cơ này tắt ở \qty{161.6}{s}, khi tốc độ là \qty{2764.1}{m/s}. Ngay trước lúc đó, công suất là $\qty{26.9}{MN} \times \qty{2764.1}{m/s} = \qty{74.4}{GW}$.

::: figure fig:pwr-saturn {fig=s15-05-saturn width=0.7}
Công suất của lực đẩy tầng thứ nhất của Saturn V ở các sự kiện trong báo cáo chuyến bay. Chỉ các chấm là dữ liệu; các đường nét đứt đánh dấu các thời điểm động cơ tắt.
:::

@fig:pwr-saturn cho thấy các giá trị này. Báo cáo chỉ cho tốc độ ở các sự kiện đó, nên hình chỉ có chấm, không có đường cong. Các giá trị này gần với công suất thật tới mức nào? Có hai điều cần lưu ý. Lực đẩy tăng khi không khí loãng dần, nên công suất thật ở trên cao lớn hơn một chút. Báo cáo cũng đo tốc độ so với tâm Trái Đất, mà Trái Đất thì quay. So với mặt đất, tốc độ nhỏ hơn, và công suất cũng nhỏ hơn: công suất của lực phụ thuộc vào việc bạn đo tốc độ so với vật nào.

Các chương sau dùng cùng ý tưởng đó cho trục quay. Tập sách về mạch điện dùng ý tưởng này cho dòng điện. Tập M1 Cơ học, Chương 6, trình bày công suất ở trình độ đại học.

::: check chk:pwr-force-times-velocity
1. Con ngựa kéo xe dọc theo con đường với lực \qty{500}{N}, ở tốc độ không đổi \qty{2.0}{m/s}. Tìm công suất của lực kéo.
2. Sợi dây kéo xe trượt tuyết với lực \qty{100}{N}, chếch lên $30^\circ$ so với hướng chuyển động, ở tốc độ \qty{1.5}{m/s}. Tìm công suất của lực kéo.
3. Hệ truyền động của ô tô cho \qty{30}{kW}. Tìm lực đẩy về phía trước ở \qty{10}{m/s} và ở \qty{30}{m/s}.
4. Ô tô có $b = \qty{0.40}{kg/m}$. Tìm công suất ở bánh xe để đạt tốc độ tối đa \qty{40}{m/s} trên đường nằm ngang.
5. Muốn tốc độ tối đa gấp ba, ô tô cần công suất gấp bao nhiêu lần?
:::
