import { useEffect, useState } from 'react';
import './App.css';
import axios from 'axios';

//map(),fillter() and reduse() these three are very important methods

function App(){

  const [students, setStudents ] = useState([])
  


  //creating varibles to store the student record.
  const [id,setID]=useState('')
  const [name,setName]=useState('')
  const [course,setCourse]=useState('')
  const [isEdit,setIsEdit]=useState(false)
  const [editId,setEditId]=useState('')


  const BASE_URL = 'https://student-management-system-30p6.onrender.com'

  async function fetchAllStudents(){
    const response = await axios.get(`${BASE_URL}/students`)
    const result = response.data
    setStudents(result)
  }



  // useEffect(function,Array)
  useEffect(()=> {
    fetchAllStudents()
  },[])


  function saveID(event){
    setID(event.target.value)
  }
  function saveName(event){
    setName(event.target.value)
  }
  function saveCourse(event){
    setCourse(event.target.value)
  }


  async function submitForm(){
    if(isEdit){
      const response = await axios.put(`${BASE_URL}/students/${editId}`,{id: id,name: name ,course: course})
      window.alert(response.data.detail)
    }else{
    const response = await axios.post(`${BASE_URL}/students`,{id: id,name: name ,course: course})
    window.alert(response.data.detail)
    }
  }

  function editData(s){
    setEditId(s.id)
    setID(s.id)
    setName(s.name)
    setCourse(s.course)
    setIsEdit(true)
  }

   async function deleteData(id){
    const response= await axios.delete(`${BASE_URL}/students/${id}`)
    fetchAllStudents()
    window.alert(response.data.detail)
   }






  return (
   <div className="container">
    <h1>Student Management System</h1>
    <form className="student-form">
      <input type="number" placeholder="ID" onChange={saveID} value={id}/>
      <input type="text" placeholder="Name" onChange={saveName} value={name}/>
      <input type="text" placeholder="Course" onChange={saveCourse}value={course}/>
      <button onClick={submitForm}>{ isEdit ? 'Update' : 'Submit' }</button>
    </form>
    <table>
      <thead>
        <tr>
          <th>ID</th>
          <th>Name</th>
          <th>Course</th>
          <th>Edit</th>
          <th>Delete</th>
        </tr>
      </thead>
      <tbody>
        { students.map((s)=>{
          return(
            <tr>
              <td>{s.id}</td>
              <td>{s.name}</td>
              <td>{s.course}</td>
              <td><button className='edit-btn' onClick={()=>{editData(s)}}>Edit</button></td>
              <td><button className='delete-btn' onClick={()=>{deleteData(s.id)}}>Delete</button></td>
            </tr>
          )
        }) }
      </tbody>
    </table>
   </div>
  )
}

export default App;