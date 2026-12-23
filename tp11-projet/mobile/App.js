import React, { useState } from 'react';
import { StyleSheet, Text, View, TextInput, TouchableOpacity, ScrollView } from 'react-native';

export default function App() {
  const [montant, setMontant] = useState('1800');
  const [anciennete, setAnciennete] = useState('30');
  const [frequence, setFrequence] = useState('4');
  const [nuit, setNuit] = useState(1);
  const [cle, setCle] = useState('');
  const [resultat, setResultat] = useState(null);
  const [erreur, setErreur] = useState('');

  async function analyser() {
    setErreur('');
    setResultat(null);
    try {
      const r = await fetch('http://127.0.0.1:8011/v1/predict', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-API-Key': cle
        },
        body: JSON.stringify({
          montant: Number(montant),
          anciennete: Number(anciennete),
          freq_24h: Number(frequence),
          nuit: nuit
        })
      });
      if (!r.ok) throw new Error('Erreur API : ' + r.status);
      setResultat(await r.json());
    } catch (e) {
      setErreur(e.message);
    }
  }

  return (
    <ScrollView contentContainerStyle={s.page}>
      <View style={s.card}>
        <Text style={s.title}>Fraud Detection</Text>
        <Text style={s.subtitle}>Application mobile - TP11 MLOps</Text>

        <Text>Cle API</Text>
        <TextInput style={s.input} value={cle} onChangeText={setCle} secureTextEntry />

        <Text>Montant</Text>
        <TextInput style={s.input} value={montant} onChangeText={setMontant} keyboardType="numeric" />

        <Text>Anciennete</Text>
        <TextInput style={s.input} value={anciennete} onChangeText={setAnciennete} keyboardType="numeric" />

        <Text>Frequence sur 24h</Text>
        <TextInput style={s.input} value={frequence} onChangeText={setFrequence} keyboardType="numeric" />

        <TouchableOpacity style={s.secondary} onPress={() => setNuit(1-nuit)}>
          <Text>Transaction nocturne : {nuit ? 'Oui' : 'Non'}</Text>
        </TouchableOpacity>

        <TouchableOpacity style={s.button} onPress={analyser}>
          <Text style={s.white}>Analyser la transaction</Text>
        </TouchableOpacity>

        {erreur ? <Text style={{color:'red'}}>{erreur}</Text> : null}

        {resultat && (
          <View style={s.result}>
            <Text style={{fontSize:22,fontWeight:'bold',color:resultat.fraude?'red':'green'}}>
              {resultat.fraude?'Fraude detectee':'Transaction normale'}
            </Text>
            <Text>Probabilite : {(resultat.probabilite*100).toFixed(2)} %</Text>
            <Text>Version : {resultat.version_modele}</Text>
            <Text>ID : {resultat.id_requete}</Text>
          </View>
        )}
      </View>
    </ScrollView>
  );
}

const s = StyleSheet.create({
  page:{flexGrow:1,backgroundColor:'#eef2f7',padding:25,alignItems:'center',justifyContent:'center'},
  card:{backgroundColor:'white',padding:25,borderRadius:20,width:'100%',maxWidth:420},
  title:{fontSize:28,fontWeight:'bold',color:'#17365d'},
  subtitle:{color:'#64748b',marginBottom:25},
  input:{borderWidth:1,borderColor:'#cbd5e1',padding:12,borderRadius:8,marginVertical:8},
  button:{backgroundColor:'#2563eb',padding:16,borderRadius:10,marginVertical:15},
  secondary:{backgroundColor:'#e2e8f0',padding:15,borderRadius:8,marginTop:10},
  white:{color:'white',fontWeight:'bold',textAlign:'center'},
  result:{backgroundColor:'#e0f2fe',padding:18,borderRadius:10}
});
